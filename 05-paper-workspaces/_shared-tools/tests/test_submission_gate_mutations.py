#!/usr/bin/env python3
"""Mutation test for submission_gate.py.

A gate that passes everything is worthless and a gate that fails everything is
noise, so neither a green run nor a red one tells you the gate works.  This does:
it copies a real workspace, injects ONE known defect of each kind, and requires
the corresponding check to produce a finding that was not there before.

    python tests/test_submission_gate_mutations.py <workspace>

Default workspace is UK11-retrofit-resilience.  Nothing is written inside the
real workspace: everything happens in a temporary copy.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
GATE = HERE.parent / "submission_gate.py"
DEFAULT_WS = HERE.parents[1] / "UK11-retrofit-resilience"
COPY_PARTS = ("manuscript", "attacks", "results", "code", "RESULTS.md",
              "README.md", "BLOCKERS.md", "figures")


class Harness:
    def __init__(self, src: Path, tmp: Path):
        self.src, self.work = src, tmp / "ws"
        self.base_msgs: dict = {}
        self._copy()

    def _copy(self):
        if self.work.exists():
            shutil.rmtree(self.work)
        self.work.mkdir(parents=True)
        for part in COPY_PARTS:
            s = self.src / part
            if s.is_dir():
                shutil.copytree(s, self.work / part)
            elif s.is_file():
                shutil.copy2(s, self.work / part)

    def restore(self):
        self._copy()

    def run(self, check: str):
        out = self.work.parent / "gate.json"
        subprocess.run([sys.executable, str(GATE), str(self.work), "--check", check,
                        "--json", str(out)], capture_output=True, text=True)
        c = json.loads(out.read_text())["checks"][0]
        # keyed on file AND line as well as message: the same wording can be a
        # pre-existing finding somewhere else in the workspace
        keys = [(f["file"], f["line"], f["message"]) for f in c["findings"]]
        if check not in self.base_msgs:
            self.base_msgs[check] = set(keys)
            return c["status"], keys, []
        new = [k for k in keys if k not in self.base_msgs[check]]
        return c["status"], keys, new

    def edit(self, rel: str, old: str, new: str, count: int = 1):
        p = self.work / rel
        t = p.read_text(encoding="utf-8")
        if old not in t:
            raise AssertionError(f"mutation anchor not found in {rel}: {old[:60]!r}")
        p.write_text(t.replace(old, new, count), encoding="utf-8")

    def edit_docx(self, rel: str, old: bytes, new: bytes):
        z = self.work / rel
        tmp = z.with_suffix(".tmp")
        with zipfile.ZipFile(z) as src, \
                zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as dst:
            for item in src.infolist():
                data = src.read(item.filename)
                if item.filename == "word/document.xml":
                    if old not in data:
                        raise AssertionError("docx mutation anchor not found")
                    data = data.replace(old, new, 1)
                dst.writestr(item, data)
        tmp.replace(z)


def mutations(h: Harness, ws: Path):
    """(name, check, apply) -- each must make its check produce a NEW finding."""
    man = "manuscript/MANUSCRIPT.md"
    body = (ws / man).read_text(encoding="utf-8")

    def first_stated_count():
        """A phrase in the response letter that states the abstract's length.

        Two spellings are accepted, because the letters are not written to a
        fixed template: the bolded ``is **251** in Rev 5`` form, and the plain
        ``runs to 250 words`` form that replaced it once the no-emphasis rule
        was applied to the letters.  Whichever is found, the mutation replaces
        its three-digit count with 999, which is the same injected defect.
        """
        text = (ws / "manuscript/response-to-reviewers.md").read_text(encoding="utf-8")
        for pat in (r"is \*\*(\d{3})\*\* in Rev", r"runs to (\d{3}) words",
                    r"is (\d{3}) words"):
            m = re.search(pat, text)
            if m:
                return m.group(0)
        return None

    yield ("stated abstract count is wrong", "abstract",
           lambda: h.edit("manuscript/response-to-reviewers.md",
                          first_stated_count(),
                          first_stated_count().replace(
                              re.search(r"\d{3}", first_stated_count()).group(0), "999")))
    yield ("a word cap is asserted with no source", "abstract",
           lambda: h.edit("manuscript/cover-letter.md", "Yours sincerely,",
                          "The abstract is within the journal's 200-word limit.\n\n"
                          "Yours sincerely,"))
    yield ("a figure in the cover letter traces nowhere", "numbers",
           lambda: h.edit("manuscript/cover-letter.md", "0.70", "0.7391"))
    yield ("a cross-reference points at nothing", "xrefs",
           lambda: h.edit(man, "Section 7.3", "Section 7.9"))
    yield ("a withdrawn claim is reinstated in RESULTS.md", "withdrawal",
           lambda: (h.work / "RESULTS.md").write_text(
               (h.work / "RESULTS.md").read_text(encoding="utf-8") +
               "\n\nThe surviving positive coefficients are infeasible as "
               "treatment effects.\n", encoding="utf-8"))
    yield ("an envelope extreme is dropped from the manuscript", "envelope",
           lambda: h.edit(man, "−1.3814", "−1.9999", 99))
    yield ("a sub-space extreme is quantified over the whole space", "subspace",
           lambda: h.edit(man,
                          "across the 72 admissible clean-controls cells our own code "
                          "enumerates, the coefficient runs from",
                          "across all specifications the coefficient runs from"))
    yield ("an American spelling appears in the body", "style",
           lambda: h.edit(man, "formalise", "formalize"))
    yield ("a citation marker is added without rebuilding the .docx", "docx",
           lambda: h.edit(man, "Goodhart and Campbell describe [1,2,3]",
                          "Goodhart and Campbell describe [1,2,3][4]"))
    docx_rel = "manuscript/" + sorted(p.name for p in (ws / "manuscript")
                                      .glob("*.docx"))[0]
    yield ("an em dash reaches the .docx", "docx",
           lambda: h.edit_docx(docx_rel, b"conditions on", b"conditions \xe2\x80\x94 on"))


def main() -> int:
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_WS
    if not src.is_dir():
        print(f"not a workspace: {src}", file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory() as td:
        h = Harness(src, Path(td))
        for check in ("abstract", "numbers", "xrefs", "withdrawal", "envelope",
                      "subspace", "style", "docx"):
            h.run(check)                              # record the baseline
        rows, ok = [], 0
        for name, check, apply in mutations(h, src):
            h.restore()
            try:
                apply()
            except AssertionError as exc:
                rows.append((name, check, "SKIP", str(exc)[:60]))
                continue
            status, msgs, new = h.run(check)
            detected = bool(new)
            ok += detected
            ev = f"{new[0][0]}:{new[0][1]} {new[0][2]}" if new else ""
            rows.append((name, check, "caught" if detected else "MISSED", ev[:60]))
        print(f"{'INJECTED DEFECT':<52} {'CHECK':<11} {'RESULT':<7} EVIDENCE")
        print("-" * 132)
        for name, check, res, ev in rows:
            print(f"{name[:51]:<52} {check:<11} {res:<7} {ev}")
        total = sum(1 for r in rows if r[2] != "SKIP")
        print(f"\n{ok} of {total} injected defects detected")
        return 0 if ok == total else 1


if __name__ == "__main__":
    sys.exit(main())
