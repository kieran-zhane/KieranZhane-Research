"""candidate_space.py -- derive the candidate space; never accept one.

WHAT THIS FIXES
---------------
Seventeen of eighteen papers in this programme carry the same defect. Robustness
is explored one dimension at a time from a chosen base cell -- vary the
clustering level holding everything else fixed, then vary the window holding
everything else fixed -- and the extremes of that STAR are published as if they
bounded the whole PRODUCT space of specifications. They do not. Every time the
product space was derived programmatically, the true extreme sat outside the
published range, and in the unfavourable direction.

A star through a base cell touches

    1 + sum_d (|D_d| - 1)      cells

out of

    prod_d |D_d|               cells.

For UK-37 that is 21 of 6,720: three tenths of one per cent. Bounds read off the
star are not bounds.

WHAT THIS MODULE DOES
---------------------
1. DISCOVERS the dimensions the pipeline varies by inspecting its source with
   `ast` -- module-level literals, config dicts, dict keys and filtered items,
   argument defaults, loop and comprehension iterables, keyword-argument
   literals, comparison switches, subscript-assigned column keys. Levels are
   read off the code. They are never passed in.
2. FORMS the full product and marks cells inadmissible only where a combination
   is IMPOSSIBLE, never where it is merely unfavourable. Every exclusion records
   a closed-vocabulary kind and a free-text reason, and every excluded cell is
   retained with the rule that excluded it.
3. EVALUATES a caller-supplied statistic over the admissible cells and returns
   the true minimum and maximum, the WINNING CELL for each, and the count of
   cells evaluated.
4. PRINTS the winning cell beside every reported extreme, as protocol v2's first
   mechanical rule requires. `ExtremeResult.claims()` cannot emit a bare number:
   every claim carries its cell.
5. REFUSES a hand-written list of levels and says why.

WHAT IT CANNOT DISCOVER -- READ THIS BEFORE TRUSTING A COUNT
-------------------------------------------------------------
A tool that silently enumerates the wrong space is worse than the defect it
replaces, because it carries authority. These are the blind spots, and they are
restated by `CandidateSpace.limitations()` in every report:

  L1  DIMENSIONS OUTSIDE THE FILES YOU POINT IT AT. It parses the sources handed
      to `add_source`. A dimension varied in a notebook, a shell wrapper, a
      Makefile, a config file in another language, or an un-added module is
      invisible. The report names every file inspected and its sha256.
  L2  DIMENSIONS VARIED BY EDITING A FILE BETWEEN RUNS. If a threshold was
      changed by hand, the run re-executed, and the number written down, the
      code carries one level and the paper carries two. No parser can see this.
      Source fingerprints are recorded so a later reader can at least tell which
      text was read.
  L3  LEVELS BUILT AT RUNTIME FROM DATA. `for w in derived_windows(df)` resolves
      to nothing statically. `data_derived()` is the honest escape hatch: it
      calls your function at build time and flags the dimension as runtime-
      derived in the report. It is not a licence to type a list.
  L4  CONTINUOUS PARAMETERS. A bandwidth or trim fraction has a continuum of
      levels; only the values the code names are enumerated. The space is a
      lower bound on the true space.
  L5  UN-AUDITED SOURCES. `add_source(..., audit=False)` reads levels from a
      file without scanning it for dimensions you may have missed. Each is
      counted and named in the report.
  L6  ORDER AND STATE. Dimensions realised by mutating global state between
      calls, rather than by a parameter, are not visible as dimensions.

Against silent under-enumeration the module fails LOUDLY rather than quietly:
every extractor raises `DiscoveryError` when it matches nothing; `build()` runs
an audit that raises `UnderEnumerationError` when a varying construct in an
audited source is claimed by no dimension and dismissed by no reason; a rule
that excludes most of the product raises; a statistic that is computable on too
few cells raises.

USAGE
-----
    import sys; sys.path.insert(0, ".../_shared-tools")
    from candidate_space import CandidateSpace, module_literal, for_loop_levels

    space = CandidateSpace(paper="UK-2", claim="A1 dAIC")
    a1 = space.add_source(".../a1_price_level_race.py", alias="a1")

    space.add_dimension("D_offset", for_loop_levels(a1, target="off"))
    space.add_dimension("D_sample", for_loop_levels(a1, target="samp"))
    space.add_dimension("D_covariate", module_literal(a1, "LEVEL"))
    space.add_dimension("D_dummy", for_loop_levels(a1, target="wd"))
    space.exclude_when("dummy_singular_on_cap_era",
                       lambda c: c["D_sample"] == "cap_era" and c["D_dummy"],
                       kind="degenerate",
                       reason="cap_in_force is identically 1 on the cap-era "
                              "subsample; the dummy duplicates the intercept "
                              "and the design matrix is singular.")
    space.build()
    res = space.extremes(statistic)
    print(res.report())

Stdlib only. Deterministic. No network, no subprocesses, no parallelism.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any, Callable, Iterable, Optional, Sequence

__all__ = [
    "CandidateSpace", "Source", "LevelSet", "Dimension", "Cell", "Provenance",
    "ExtremeResult", "SkipCell",
    "CandidateSpaceError", "HandWrittenSpaceError", "DiscoveryError",
    "UnderEnumerationError", "InadmissibilityError", "CoverageError",
    "SpaceTooLargeError", "InertDimensionError",
    "module_literal", "subscript_assign", "dict_keys", "dict_values",
    "dict_items_where", "for_loop_levels", "keyword_literals", "keyword_names",
    "arg_default", "off_level", "function_level", "assigned_subscript_keys",
    "comparison_literals", "data_derived",
    "EXCLUSION_KINDS", "LIMITATIONS",
]

VERSION = "1.0"


# ===========================================================================
# Errors. Every one of these is a loud failure by design.
# ===========================================================================
class CandidateSpaceError(Exception):
    """Base class for every refusal this module makes."""


class HandWrittenSpaceError(CandidateSpaceError):
    """Raised when levels are supplied rather than derived. That is the defect."""


class DiscoveryError(CandidateSpaceError):
    """An extractor matched nothing, or matched something it cannot resolve."""


class UnderEnumerationError(CandidateSpaceError):
    """An audited source varies something no dimension claims."""


class InadmissibilityError(CandidateSpaceError):
    """An exclusion rule is malformed, or excludes on grounds of preference."""


class CoverageError(CandidateSpaceError):
    """The statistic was computable on too few admissible cells to bound anything."""


def _trace_extremes(paper, lo, lo_cell, hi, hi_cell) -> None:
    """Append every computed extreme to $ENVELOPE_TRACE, if it is set.

    envelope_freshness.py checks that what a paper PUBLISHES still matches what
    its code COMPUTES. Scraping stdout for that could not work: every paper
    prints its extremes in its own words, and a scraper that fails to recognise
    a format reports "nothing to compare", which reads exactly like a pass. The
    trace is emitted from the one place every envelope in the programme goes
    through instead, so no paper can be checked by not being looked at.

    Silent and no-op unless the variable is set, so ordinary runs are unchanged.
    Never raises: a failure to write a diagnostic must not fail an analysis.
    """
    import os
    path = os.environ.get("ENVELOPE_TRACE")
    if not path:
        return
    try:
        rec = {"paper": paper,
               "min": float(lo), "min_cell": lo_cell.label(),
               "max": float(hi), "max_cell": hi_cell.label()}
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec) + "\n")
    except Exception:
        pass


class InertDimensionError(CandidateSpaceError):
    """A declared dimension never moves the statistic anywhere in the space.

    Two very different things produce this, and the tool cannot tell them
    apart, which is why it refuses instead of guessing:

    1. The statistic never reads the dimension. This is a BUG and it silently
       shrinks the space. UK-22 shipped one: D_thin carried levels "TIER_A" and
       "THIN", the statistic compared against "tier_A_only", and every cell fell
       through to the union branch. All 120 cells evaluated one definition, the
       published minimum was 4.1676 when the true one was 1.8905, and the
       winning-cell labels named a level that had never been used. The envelope
       appeared to corroborate the paper's own star, which is the worst way for
       this to fail.

    2. The statistic genuinely does not depend on the dimension. That is a real
       finding and often a publishable one: UK-26's four-cell space is
       degenerate to six decimal places because the silence leg consumes
       neither construct, which is exactly how the paper learned its thresholds
       sit outside every derivable space.

    Acknowledge case 2 with inert_ok={"D_name": "why"}. Never use it to quiet
    case 1: check first that the statistic actually reads the level.
    """


class SpaceTooLargeError(CandidateSpaceError):
    """The product exceeds the materialisation cap. Stratify rather than guess."""


class SkipCell(Exception):
    """Raise inside a statistic when a cell is not computable on the data.

    This is a DATA gap, not an admissibility judgement: the cell stays in the
    space, is counted as skipped, and its reason is reported.
    """

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


# The closed vocabulary of reasons a cell may be excluded. A combination may be
# excluded only because it CANNOT EXIST, never because it is inconvenient.
EXCLUSION_KINDS = {
    "structural": "the two levels name the same knob, so the pair is not a "
                  "distinct specification",
    "undefined": "one level makes the other enter no formula, so the pair has "
                 "no meaning to define",
    "degenerate": "the design, estimator or denominator collapses (singular, "
                  "zero, empty) under the pair",
    "not_published": "the source data does not publish the quantity the pair "
                     "requires, at that granularity",
    "out_of_universe": "the pair names a period, entity or regime that the "
                       "register places outside the estimand",
}

# Words that betray an exclusion made on grounds of preference rather than
# impossibility. Excluding the unfavourable corner IS the defect.
_PREFERENCE_WORDS = (
    "unfavourable", "unfavorable", "conservative", "implausible", "prefer",
    "adverse", "inconvenient", "cherry", "too noisy", "wrong sign",
    "does not support", "doesn't support", "weakens", "against the claim",
    "not credible", "outlier", "we exclude because", "hurts",
)

LIMITATIONS = [
    ("L1", "Dimensions varied outside the files added to this space are "
           "invisible. Only the sources listed in this report were parsed."),
    ("L2", "Dimensions varied by EDITING A FILE BETWEEN RUNS are invisible: the "
           "code carries one level where the paper carries several. Source "
           "sha256 fingerprints are recorded so a reader can tell what was read."),
    ("L3", "Levels constructed at runtime from data do not resolve statically. "
           "Dimensions built with data_derived() are flagged as runtime-derived."),
    ("L4", "Continuous parameters are enumerated only at the values the code "
           "names, so the space is a LOWER BOUND on the true space."),
    ("L5", "Sources added with audit=False were read for levels but not scanned "
           "for dimensions that may have been missed."),
    ("L6", "Dimensions realised by mutating global state between calls, rather "
           "than by a parameter, are not visible as dimensions."),
]


# ===========================================================================
# Value objects
# ===========================================================================
class Provenance:
    """Where a level set came from. Every level must be anchored to real code."""

    __slots__ = ("extractor", "file", "lineno", "source_line", "detail", "key")

    def __init__(self, extractor: str, file: str, lineno: int,
                 source_line: str = "", detail: str = "", key: str = ""):
        self.extractor = extractor
        self.file = str(file)
        self.lineno = int(lineno)
        self.source_line = source_line.strip()
        self.detail = detail
        self.key = key or f"{Path(file).name}:{lineno}"

    def __repr__(self):
        return f"<{self.extractor} {Path(self.file).name}:{self.lineno}>"

    def line(self) -> str:
        s = f"{Path(self.file).name}:{self.lineno} via {self.extractor}"
        if self.detail:
            s += f" ({self.detail})"
        if self.source_line:
            src = self.source_line
            if len(src) > 96:
                src = src[:93] + "..."
            s += f"  ->  {src}"
        return s

    def to_json(self) -> dict:
        return {"extractor": self.extractor, "file": self.file,
                "lineno": self.lineno, "detail": self.detail,
                "source_line": self.source_line}


class LevelSet:
    """Levels plus the provenance that produced them. The only thing a
    dimension may be built from. Constructing one requires an extractor."""

    __slots__ = ("levels", "provenance", "runtime_derived")

    def __init__(self, levels: Sequence, provenance: Sequence[Provenance],
                 runtime_derived: bool = False):
        prov = tuple(provenance)
        if not prov:
            raise HandWrittenSpaceError(
                "a LevelSet with no provenance is a hand-written list. Levels "
                "must be read off the pipeline source by an extractor.")
        seen, out = set(), []
        for v in levels:
            try:
                hash(v)
            except TypeError as exc:
                raise DiscoveryError(
                    f"level {v!r} is unhashable; levels must be hashable so "
                    f"cells can be compared and counted") from exc
            if v not in seen:
                seen.add(v)
                out.append(v)
        self.levels = tuple(out)
        self.provenance = prov
        self.runtime_derived = bool(runtime_derived)

    def __len__(self):
        return len(self.levels)

    def __repr__(self):
        return f"LevelSet({list(self.levels)!r}, {list(self.provenance)!r})"

    def __add__(self, other: "LevelSet") -> "LevelSet":
        """Union two derived level sets, keeping both provenances."""
        if not isinstance(other, LevelSet):
            raise HandWrittenSpaceError(
                "LevelSet may only be combined with another LevelSet. Adding a "
                "plain list would smuggle a hand-written level into a derived "
                "space, which is the defect this module exists to remove.")
        return LevelSet(self.levels + other.levels,
                        self.provenance + other.provenance,
                        self.runtime_derived or other.runtime_derived)

    def map(self, fn: Callable[[Any], Any]) -> "LevelSet":
        """Relabel derived levels, keeping provenance. Relabelling only: the
        result must have the same number of levels as the source."""
        out = LevelSet([fn(v) for v in self.levels], self.provenance,
                       self.runtime_derived)
        if len(out) != len(self):
            raise DiscoveryError(
                f"map() collapsed {len(self)} derived levels to {len(out)}; a "
                f"relabelling must be injective, or levels are being dropped")
        return out

    def select(self, pred: Callable[[Any], bool], why: str) -> "LevelSet":
        """Keep the derived levels satisfying a predicate. `why` is recorded."""
        kept = [v for v in self.levels if pred(v)]
        if not kept:
            raise DiscoveryError(f"select({why!r}) kept no levels of "
                                 f"{list(self.levels)!r}")
        prov = tuple(Provenance(p.extractor + f"|select:{why}", p.file, p.lineno,
                                p.source_line, p.detail, p.key)
                     for p in self.provenance)
        return LevelSet(kept, prov, self.runtime_derived)

    def as_single_level(self, label=None) -> "LevelSet":
        """Collapse the derived values into ONE level (a tuple, or `label`).

        For a contrast that is the estimand itself -- regulated against
        non-regulated -- the pair is a single specification, not two.
        """
        lvl = label if label is not None else tuple(self.levels)
        return LevelSet([lvl], self.provenance, self.runtime_derived)


class Dimension:
    __slots__ = ("name", "levels", "provenance", "role", "runtime_derived")

    def __init__(self, name: str, levelset: LevelSet, role: str):
        self.name = name
        self.levels = levelset.levels
        self.provenance = levelset.provenance
        self.role = role
        self.runtime_derived = levelset.runtime_derived

    def __len__(self):
        return len(self.levels)

    def to_json(self) -> dict:
        return {"name": self.name, "role": self.role,
                "n_levels": len(self.levels),
                "levels": [_jsonable(v) for v in self.levels],
                "runtime_derived": self.runtime_derived,
                "provenance": [p.to_json() for p in self.provenance]}


class Cell:
    """One point of the product space. Hashable, ordered, and self-labelling."""

    __slots__ = ("_d", "_t")

    def __init__(self, mapping):
        self._d = dict(mapping)
        self._t = tuple(self._d.items())

    def __getitem__(self, k):
        return self._d[k]

    def get(self, k, default=None):
        return self._d.get(k, default)

    def __contains__(self, k):
        return k in self._d

    def __iter__(self):
        return iter(self._d)

    def items(self):
        return self._d.items()

    def as_dict(self) -> dict:
        return dict(self._d)

    def __eq__(self, other):
        return isinstance(other, Cell) and self._t == other._t

    def __hash__(self):
        return hash(self._t)

    def merge(self, other: "Cell") -> "Cell":
        d = dict(self._d)
        d.update(other._d)
        return Cell(d)

    def label(self, sep: str = " | ") -> str:
        return sep.join(f"{k}={_short(v)}" for k, v in self._t)

    def __repr__(self):
        return f"Cell({self.label()})"

    def to_json(self) -> dict:
        return {k: _jsonable(v) for k, v in self._t}


class Rule:
    """An admissibility rule. Excludes only the impossible."""

    __slots__ = ("name", "predicate", "kind", "reason", "n_excluded")

    def __init__(self, name, predicate, kind, reason):
        if kind not in EXCLUSION_KINDS:
            raise InadmissibilityError(
                f"exclusion kind {kind!r} is not in the closed vocabulary "
                f"{sorted(EXCLUSION_KINDS)}. A cell may be excluded only "
                f"because it cannot exist.")
        reason = (reason or "").strip()
        if len(reason) < 25:
            raise InadmissibilityError(
                f"rule {name!r} needs a reason of at least 25 characters "
                f"stating why the combination is IMPOSSIBLE. Got {reason!r}.")
        low = reason.lower()
        for w in _PREFERENCE_WORDS:
            if w in low:
                raise InadmissibilityError(
                    f"rule {name!r} gives {w!r} as grounds for exclusion. That "
                    f"is a preference, not an impossibility. Dropping cells "
                    f"because they are unfavourable is the defect this module "
                    f"exists to remove; such a cell must stay in the space and "
                    f"be reported as the extreme if it is the extreme.")
        self.name = name
        self.predicate = predicate
        self.kind = kind
        self.reason = reason
        self.n_excluded = 0

    def to_json(self) -> dict:
        return {"name": self.name, "kind": self.kind, "reason": self.reason,
                "kind_meaning": EXCLUSION_KINDS[self.kind],
                "n_cells_excluded": self.n_excluded}


class Construct:
    """A varying construct found by the audit scanner.

    `key` identifies the LEVEL SET, not the line, so every site iterating the
    same levels is one judgement: a dimension is a level set.
    """

    __slots__ = ("file", "lineno", "kind", "key", "snippet", "n_levels",
                 "levels", "sites")

    def __init__(self, file, lineno, kind, key, snippet, n_levels, levels=None):
        self.file = str(file)
        self.lineno = int(lineno)
        self.kind = kind
        self.key = key
        self.snippet = snippet.strip()[:110]
        self.n_levels = n_levels
        self.levels = list(levels) if levels is not None else None
        self.sites = [int(lineno)]

    def line(self) -> str:
        where = (f"{Path(self.file).name}:{self.lineno}"
                 + (f" (+{len(self.sites) - 1} more site(s))"
                    if len(self.sites) > 1 else ""))
        s = f"{where}  {self.kind} [{self.key}] {self.n_levels} levels"
        if self.levels is not None:
            s += "  " + str([_short(x, 18) for x in self.levels[:6]])
        return s + f"\n           {self.snippet}"

    def to_json(self) -> dict:
        return {"file": self.file, "lineno": self.lineno, "kind": self.kind,
                "key": self.key, "snippet": self.snippet,
                "n_levels": self.n_levels, "sites": self.sites,
                "levels": None if self.levels is None
                else [_jsonable(x) for x in self.levels[:20]]}


def _short(v, n=34):
    s = str(v)
    return s if len(s) <= n else s[:n - 3] + "..."


def _jsonable(v):
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _jsonable(x) for k, x in v.items()}
    return str(v)


# ===========================================================================
# Source parsing and static resolution
# ===========================================================================
_SAFE_CALLS = {"list", "tuple", "set", "frozenset", "sorted", "range", "len",
               "sum", "abs", "round", "min", "max", "str", "int", "float",
               "bool", "reversed"}


class Source:
    """A parsed pipeline source file, fingerprinted."""

    __slots__ = ("path", "text", "lines", "tree", "sha256", "audit", "alias",
                 "_env", "_peers")

    def __init__(self, path, audit: bool = True, alias: str = ""):
        p = Path(path).resolve()
        if not p.is_file():
            raise DiscoveryError(f"source not found: {p}")
        self.path = p
        self.text = p.read_text(encoding="utf-8", errors="replace")
        self.lines = self.text.splitlines()
        try:
            self.tree = ast.parse(self.text, filename=str(p))
        except SyntaxError as exc:
            raise DiscoveryError(f"cannot parse {p}: {exc}") from exc
        self.sha256 = hashlib.sha256(self.text.encode("utf-8", "replace")).hexdigest()
        self.audit = bool(audit)
        self.alias = alias or p.stem
        self._env = _module_env(self.tree)
        self._peers: list = []

    @property
    def name(self) -> str:
        return self.path.name

    def line(self, lineno: int) -> str:
        if 1 <= lineno <= len(self.lines):
            return self.lines[lineno - 1]
        return ""

    def prov(self, extractor: str, node, detail: str = "", key: str = "") -> Provenance:
        ln = getattr(node, "lineno", 0)
        return Provenance(extractor, self.path, ln, self.line(ln), detail, key)

    def resolve(self, node):
        return _resolve(node, self, 0)

    def to_json(self) -> dict:
        return {"file": str(self.path), "sha256": self.sha256,
                "audited": self.audit, "alias": self.alias,
                "n_lines": len(self.lines)}


def _module_env(tree: ast.Module) -> dict:
    """Module-level NAME = <expr> bindings, in source order."""
    env = {}
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    env.setdefault(t.id, node.value)
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) \
                and node.value is not None:
            env.setdefault(node.target.id, node.value)
    return env


def _resolve(node, src: "Source", depth: int):
    """Statically evaluate a literal-ish expression, chasing module-level names.

    Deliberately narrow: constants, containers, safe pure builtins, list/int
    arithmetic, and names bound at module level in this source or a peer. Any
    dependence on runtime data raises, which is what forces `data_derived()`
    to be used explicitly rather than a wrong value being invented.
    """
    if depth > 25:
        raise DiscoveryError("expression nests too deeply to resolve statically")
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        vals = [_resolve(e, src, depth + 1) for e in node.elts]
        if isinstance(node, ast.Tuple):
            return tuple(vals)
        if isinstance(node, ast.Set):
            return list(dict.fromkeys(vals))
        return vals
    if isinstance(node, ast.Dict):
        return {_resolve(k, src, depth + 1): _resolve(v, src, depth + 1)
                for k, v in zip(node.keys, node.values) if k is not None}
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _resolve(node.operand, src, depth + 1)
        return -v if isinstance(node.op, ast.USub) else +v
    if isinstance(node, ast.BinOp):
        a = _resolve(node.left, src, depth + 1)
        b = _resolve(node.right, src, depth + 1)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Mult):
            return a * b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Div):
            return a / b
        raise DiscoveryError(f"unsupported operator {type(node.op).__name__}")
    if isinstance(node, ast.Name):
        return _resolve_name(node.id, src, depth)
    if isinstance(node, ast.Attribute):
        # `A5.BASE_YEAR` -- resolve the attribute name across the added sources.
        return _resolve_name(node.attr, src, depth, attribute_of=_attr_base(node))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) \
            and node.func.id in _SAFE_CALLS:
        fn = node.func.id
        args = [_resolve(a, src, depth + 1) for a in node.args]
        try:
            if fn == "sorted":
                base = args[0]
                return sorted(base.keys() if isinstance(base, dict) else base)
            if fn == "list":
                base = args[0] if args else []
                return list(base.keys() if isinstance(base, dict) else base)
            if fn == "range":
                return list(range(*[int(a) for a in args]))
            if fn in ("tuple", "set", "frozenset"):
                base = args[0] if args else []
                seq = list(base.keys() if isinstance(base, dict) else base)
                return tuple(seq) if fn == "tuple" else list(dict.fromkeys(seq))
        except Exception as exc:                                # noqa: BLE001
            raise DiscoveryError(
                f"{fn}(...) at line {getattr(node, 'lineno', '?')} of "
                f"{src.name} does not evaluate statically: {exc}") from exc
        try:
            return {"len": len, "sum": sum, "abs": abs, "round": round,
                    "min": min, "max": max, "str": str, "int": int,
                    "float": float, "bool": bool,
                    "reversed": lambda x: list(reversed(x))}[fn](*args)
        except Exception as exc:                                # noqa: BLE001
            raise DiscoveryError(
                f"{fn}(...) at line {getattr(node, 'lineno', '?')} of "
                f"{src.name} does not evaluate statically: {exc}") from exc
    raise DiscoveryError(
        f"cannot statically resolve {type(node).__name__} at line "
        f"{getattr(node, 'lineno', '?')} of {src.name}. If the levels are built "
        f"from data at runtime, use data_derived() -- do not type a list.")


def _attr_base(node: ast.Attribute) -> str:
    v = node.value
    return v.id if isinstance(v, ast.Name) else ""


def _resolve_name(name: str, src: "Source", depth: int, attribute_of: str = ""):
    """Look a name up in this source, then in peers. Ambiguity is fatal."""
    if attribute_of:
        # `MOD.NAME` is never the local binding of NAME -- consulting src._env
        # here would make `BASE_YEAR = A5.BASE_YEAR` resolve to itself.
        for peer in src._peers:
            if peer.alias == attribute_of and name in peer._env:
                return _resolve(peer._env[name], peer, depth + 1)
    elif name in src._env:
        return _resolve(src._env[name], src, depth + 1)
    hits = []
    for peer in src._peers:
        if peer is src:
            continue
        if name in peer._env:
            try:
                hits.append((peer, _resolve(peer._env[name], peer, depth + 1)))
            except DiscoveryError:
                continue
    if not hits:
        raise DiscoveryError(
            f"name {name!r} is not bound at module level in {src.name} or in any "
            f"added source; add the module that defines it, or the space would "
            f"be built on a guess")
    distinct = {repr(v) for _, v in hits}
    if len(distinct) > 1:
        where = ", ".join(f"{p.name}={v!r}" for p, v in hits)
        raise DiscoveryError(
            f"name {name!r} resolves differently in different sources ({where}); "
            f"refusing to pick one")
    return hits[0][1]


# ===========================================================================
# Extractors. Each returns a LevelSet or raises DiscoveryError. None of them
# accepts a level from the caller.
# ===========================================================================
def _find_assign(src: Source, name: str):
    for node in src.tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == name:
                    return node
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) \
                and node.target.id == name and node.value is not None:
            return node
    return None


def module_literal(src: Source, name: str) -> LevelSet:
    """Levels from a module-level `NAME = <literal>` binding.

    Resolves names and list concatenation, so `COVS = LEVEL + BACKWARD + [MARGIN]`
    yields the full covariate family rather than failing.
    """
    node = _find_assign(src, name)
    if node is None:
        raise DiscoveryError(
            f"no module-level assignment to {name!r} in {src.name}")
    val = src.resolve(node.value)
    if isinstance(val, dict):
        val = list(val.keys())
    if isinstance(val, (str, bytes)) or not isinstance(val, (list, tuple)):
        val = [val]
    return LevelSet(list(val), [src.prov("module_literal", node, detail=name,
                                         key=f"name:{name}")])


def subscript_assign(src: Source, container: str, key) -> LevelSet:
    """Levels from `container["key"] = <literal>`, e.g. a config dict entry."""
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Assign):
            continue
        for t in node.targets:
            if isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) \
                    and t.value.id == container:
                try:
                    k = src.resolve(t.slice)
                except DiscoveryError:
                    continue
                if k == key:
                    val = src.resolve(node.value)
                    if isinstance(val, dict):
                        val = list(val.keys())
                    if isinstance(val, (str, bytes)) or not isinstance(val, (list, tuple)):
                        val = [val]
                    return LevelSet(list(val), [src.prov(
                        "subscript_assign", node, detail=f"{container}[{key!r}]",
                        key=f"sub:{container}:{key}")])
    raise DiscoveryError(f"no assignment to {container}[{key!r}] in {src.name}")


def dict_keys(src: Source, name: str) -> LevelSet:
    """Levels from the KEYS of a module-level dict, values left unevaluated.

    Values are often numpy arrays or calls; the keys are the levels.
    """
    node = _find_assign(src, name)
    if node is None or not isinstance(node.value, ast.Dict):
        raise DiscoveryError(f"no module-level dict {name!r} in {src.name}")
    keys = []
    for k in node.value.keys:
        if k is None:
            raise DiscoveryError(f"{name} in {src.name} uses ** unpacking; "
                                 f"its key set is not statically known")
        keys.append(src.resolve(k))
    if not keys:
        raise DiscoveryError(f"{name} in {src.name} is an empty dict")
    return LevelSet(keys, [src.prov("dict_keys", node, detail=name,
                                    key=f"name:{name}")])


def dict_values(src: Source, name: str, keys: Optional[Sequence] = None) -> LevelSet:
    """Levels from the VALUES of a module-level dict, optionally at given keys."""
    node = _find_assign(src, name)
    if node is None or not isinstance(node.value, ast.Dict):
        raise DiscoveryError(f"no module-level dict {name!r} in {src.name}")
    d = src.resolve(node.value)
    if keys is not None:
        missing = [k for k in keys if k not in d]
        if missing:
            raise DiscoveryError(f"{name} in {src.name} has no keys {missing}")
        vals = [d[k] for k in keys]
    else:
        vals = list(d.values())
    if not vals:
        raise DiscoveryError(f"{name} in {src.name} yielded no values")
    return LevelSet(vals, [src.prov("dict_values", node,
                                    detail=f"{name} keys={keys}",
                                    key=f"name:{name}")])


def dict_items_where(src: Source, name: str,
                     predicate: Callable[[Any, Any], bool],
                     why: str = "") -> LevelSet:
    """Levels: the keys of a module-level dict whose (key, value) satisfies a
    predicate. The predicate is a rule over the code's own vocabulary, so the
    levels remain derived -- e.g. every MLAR item whose verified label names a
    possession flow."""
    node = _find_assign(src, name)
    if node is None or not isinstance(node.value, ast.Dict):
        raise DiscoveryError(f"no module-level dict {name!r} in {src.name}")
    d = src.resolve(node.value)
    keys = [k for k, v in d.items() if predicate(k, v)]
    if not keys:
        raise DiscoveryError(
            f"predicate {why or '<anonymous>'} selected no keys of {name} in "
            f"{src.name}; refusing to build an empty dimension")
    return LevelSet(keys, [src.prov("dict_items_where", node,
                                    detail=f"{name} where {why}",
                                    key=f"name:{name}")])


def _iter_loops(tree):
    """Every `for` statement and comprehension clause, with its target."""
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.AsyncFor)):
            yield node, node.iter, node.target
        elif isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp,
                               ast.DictComp)):
            for gen in node.generators:
                yield node, gen.iter, gen.target


def _target_index(target, name: str) -> Optional[int]:
    """Position of `name` in a loop target: 0 for `for x in`, k for a tuple."""
    if isinstance(target, ast.Name):
        return 0 if target.id == name else None
    if isinstance(target, (ast.Tuple, ast.List)):
        for i, el in enumerate(target.elts):
            if isinstance(el, ast.Name) and el.id == name:
                return i
    return None


def for_loop_levels(src: Source, select: Optional[Callable[[Any], Any]] = None,
                    target: Optional[str] = None, why: str = "") -> LevelSet:
    """Levels from the literal iterables the pipeline loops over.

    `target` selects loops by the pipeline's OWN loop-variable name, and unpacks
    tuple targets at the right position: `for samp in [...]` is picked out by
    target="samp", and `for sec, name in [...]` by target="name". This keys the
    extraction to the code's vocabulary rather than to the levels, so nothing is
    hand-written.

    `select` maps one loop element to a level, or returns None to skip it --
    which is how sheet identifiers are picked out of
    `for sheet, tag in [("1.4", ...), ("1.6", ...)]`.
    """
    levels, prov = [], []
    for node, it, tgt in _iter_loops(src.tree):
        idx = None
        if target is not None:
            idx = _target_index(tgt, target)
            if idx is None:
                continue
        try:
            vals = _resolve(it, src, 0)
        except DiscoveryError:
            continue
        if not isinstance(vals, (list, tuple)) or len(vals) < 1:
            continue
        got = []
        for v in vals:
            if idx is not None and isinstance(tgt, (ast.Tuple, ast.List)):
                if not isinstance(v, (list, tuple)) or idx >= len(v):
                    continue
                v = v[idx]
            lv = v if select is None else select(v)
            if lv is not None:
                got.append(lv)
        if got:
            levels.extend(got)
            prov.append(src.prov(
                "for_loop_levels", node,
                detail=why or (f"loop over `{target}`" if target
                               else "literal loop iterable")))
    if not levels:
        raise DiscoveryError(
            f"no literal loop iterable in {src.name} yielded a level"
            + (f" for target={target!r}" if target else "")
            + (f" under select={why!r}" if why else "")
            + "; the dimension would be empty")
    return LevelSet(levels, prov)


def keyword_literals(src: Source, argname: str,
                     func: Optional[str] = None) -> LevelSet:
    """Levels from every literal passed as `argname=<literal>` in the file."""
    levels, prov = [], []
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Call):
            continue
        if func is not None:
            fn = node.func
            nm = fn.id if isinstance(fn, ast.Name) else (
                fn.attr if isinstance(fn, ast.Attribute) else "")
            if nm != func:
                continue
        for kw in node.keywords:
            if kw.arg != argname:
                continue
            try:
                v = _resolve(kw.value, src, 0)
            except DiscoveryError:
                continue
            levels.append(v)
            prov.append(src.prov("keyword_literals", node, detail=f"{argname}=",
                                 key=f"kw:{argname}"))
    if not levels:
        raise DiscoveryError(
            f"no literal {argname}= keyword argument in {src.name}")
    return LevelSet(levels, prov)


def keyword_names(src: Source, argname: str) -> LevelSet:
    """Levels from the SYMBOLS passed as `argname=<name>`.

    Used where the pipeline switches between objects it built earlier -- the two
    reference distributions passed as `standard=reg09` / `standard=non09`. The
    symbol is the level; its value is the caller's to compute.
    """
    levels, prov = [], []
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Call):
            continue
        for kw in node.keywords:
            if kw.arg == argname and isinstance(kw.value, ast.Name):
                levels.append(kw.value.id)
                prov.append(src.prov("keyword_names", node,
                                     detail=f"{argname}=<name>",
                                     key=f"kw:{argname}"))
    if not levels:
        raise DiscoveryError(f"no {argname}=<name> keyword argument in {src.name}")
    return LevelSet(levels, prov)


def arg_default(src: Source, func: str, argname: str) -> LevelSet:
    """The single level a function argument defaults to. Usually the base cell's
    coordinate on that dimension, which is exactly what a star holds fixed."""
    for node in ast.walk(src.tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                or node.name != func:
            continue
        a = node.args
        pos = list(a.posonlyargs) + list(a.args)
        offset = len(pos) - len(a.defaults)
        for i, arg in enumerate(pos[offset:]):
            if arg.arg == argname:
                v = _resolve(a.defaults[i], src, 0)
                return LevelSet([v], [src.prov(
                    "arg_default", node, detail=f"{func}({argname}=)",
                    key=f"def:{func}:{argname}")])
        for arg, d in zip(a.kwonlyargs, a.kw_defaults):
            if arg.arg == argname and d is not None:
                v = _resolve(d, src, 0)
                return LevelSet([v], [src.prov(
                    "arg_default", node, detail=f"{func}({argname}=)",
                    key=f"def:{func}:{argname}")])
        raise DiscoveryError(
            f"{func}() in {src.name} has no defaulted argument {argname!r}")
    raise DiscoveryError(f"no function {func}() in {src.name}")


def off_level(label, anchor: LevelSet):
    """The 'switch off' level of an optional knob, anchored to the code.

    A knob whose argument defaults to None/False/0 has an off position that is a
    real level of the specification space but appears in the source only as that
    sentinel. This names it, and REFUSES unless the anchor really is a sentinel,
    so it cannot be used to invent a level.
    """
    if not isinstance(anchor, LevelSet):
        raise HandWrittenSpaceError(
            "off_level() needs a LevelSet anchor from arg_default(); a bare "
            "value would be a hand-written level")
    if len(anchor) != 1:
        raise DiscoveryError(
            f"off_level() anchor must carry exactly one value, got {len(anchor)}")
    v = anchor.levels[0]
    if not (v is None or v is False or v == 0 or v == ""):
        raise DiscoveryError(
            f"off_level() anchor resolves to {v!r}, which is not an off "
            f"sentinel (None/False/0/''). This knob has no off position in the "
            f"code, so naming one would invent a level.")
    prov = tuple(Provenance("off_level", p.file, p.lineno, p.source_line,
                            f"{p.detail} defaults to {v!r} -> level {label!r}",
                            p.key) for p in anchor.provenance)
    return LevelSet([label], prov)


def function_level(label, src: Source, funcname: str) -> LevelSet:
    """A level naming an estimator the pipeline DEFINES, anchored to its def."""
    for node in ast.walk(src.tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                and node.name == funcname:
            return LevelSet([label], [src.prov(
                "function_level", node,
                detail=f"def {funcname}() -> level {label!r}",
                key=f"def:{funcname}")])
    raise DiscoveryError(
        f"no function {funcname}() in {src.name}; refusing to name a level "
        f"after an estimator the pipeline does not define")


def assigned_subscript_keys(src: Source, within: Optional[str] = None,
                            container: Optional[str] = None) -> LevelSet:
    """Levels from the string keys assigned as `frame["key"] = ...`.

    This is how a denominator-base or column-choice dimension is recovered: the
    admissible bases are exactly the columns the panel builder constructs.
    f-string keys are skipped, since those are index families, not levels.
    """
    scopes = []
    if within is None:
        scopes.append(src.tree)
    else:
        for node in ast.walk(src.tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) \
                    and node.name == within:
                scopes.append(node)
        if not scopes:
            raise DiscoveryError(f"no function {within}() in {src.name}")
    keys, prov = [], []
    for scope in scopes:
        for node in ast.walk(scope):
            if not isinstance(node, ast.Assign):
                continue
            for t in node.targets:
                if not isinstance(t, ast.Subscript) or not isinstance(t.value, ast.Name):
                    continue
                if container is not None and t.value.id != container:
                    continue
                sl = t.slice
                if isinstance(sl, ast.Constant) and isinstance(sl.value, str):
                    keys.append(sl.value)
                    prov.append(src.prov(
                        "assigned_subscript_keys", node,
                        detail=f"{t.value.id}[{sl.value!r}] = ..."
                               + (f" in {within}()" if within else ""),
                        key=f"col:{within or '*'}"))
    if not keys:
        raise DiscoveryError(
            f"no literal string subscript assignment found in {src.name}"
            + (f" within {within}()" if within else ""))
    return LevelSet(keys, prov)


def comparison_literals(src: Source, varname: str) -> LevelSet:
    """Levels from the literals a variable is compared against.

    `if conv == "prevQ4": ... elif conv == "mean4Q":` is a switch, and its arms
    are levels. A switch with an arm the paper never varied is a classic
    under-enumeration, so this is worth reaching for.
    """
    levels, prov = [], []
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Compare):
            continue
        left = node.left
        if not (isinstance(left, ast.Name) and left.id == varname):
            continue
        for op, comp in zip(node.ops, node.comparators):
            if not isinstance(op, (ast.Eq, ast.In)):
                continue
            try:
                v = _resolve(comp, src, 0)
            except DiscoveryError:
                continue
            vs = v if isinstance(v, (list, tuple)) and isinstance(op, ast.In) else [v]
            levels.extend(vs)
            prov.append(src.prov("comparison_literals", node,
                                 detail=f"{varname} == ...",
                                 key=f"cmp:{varname}"))
    if not levels:
        raise DiscoveryError(f"no literal comparison against {varname!r} in {src.name}")
    return LevelSet(levels, prov)


def data_derived(fn: Callable[[], Iterable], anchor: LevelSet,
                 note: str) -> LevelSet:
    """The one honest escape hatch: levels COMPUTED from data at build time.

    `fn` is called now and its output becomes the levels. `anchor` ties the
    dimension to the code construct that consumes them, so the dimension is
    still located in the pipeline. The result is flagged runtime_derived and
    named as such in every report, because limitation L3 applies to it.

    This is not a place to type a list. `fn` must be callable; a list is refused.
    """
    if not callable(fn):
        raise HandWrittenSpaceError(
            "data_derived() takes a CALLABLE that computes the levels from the "
            "data. A list of levels is a hand-written candidate set, which is "
            "the defect this module exists to remove.")
    if not isinstance(anchor, LevelSet):
        raise HandWrittenSpaceError(
            "data_derived() needs a LevelSet anchor locating the code that "
            "consumes these levels")
    if not note or len(note) < 20:
        raise DiscoveryError(
            "data_derived() needs a note of at least 20 characters saying what "
            "the function computes and from which input")
    vals = list(fn())
    if not vals:
        raise DiscoveryError("data_derived() function returned no levels")
    prov = tuple(Provenance("data_derived", p.file, p.lineno, p.source_line,
                            f"{note} [runtime-derived, limitation L3]", p.key)
                 for p in anchor.provenance)
    return LevelSet(vals, prov, runtime_derived=True)


# ===========================================================================
# The audit scanner: find varying constructs no dimension claims.
# ===========================================================================
def _scan_constructs(src: Source) -> list:
    found, seen = [], set()

    def add(node, kind, key, n, levels=None):
        ln = getattr(node, "lineno", 0)
        sig = (ln, kind, key)
        if sig in seen:
            return
        seen.add(sig)
        found.append(Construct(src.path, ln, kind, key or f"line:{ln}",
                               src.line(ln), n, levels))

    # module-level list/tuple/dict literals with two or more entries
    for node in src.tree.body:
        tgt, val = None, None
        if isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name):
            tgt, val = node.targets[0].id, node.value
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            tgt, val = node.target.id, node.value
        if tgt is None or val is None:
            continue
        if isinstance(val, (ast.List, ast.Tuple, ast.Set)) and len(val.elts) >= 2:
            add(node, "module_sequence", f"name:{tgt}", len(val.elts))
        elif isinstance(val, ast.Dict) and len(val.keys) >= 2:
            add(node, "module_dict", f"name:{tgt}", len(val.keys))
        elif isinstance(val, (ast.BinOp, ast.Call)):
            try:
                v = _resolve(val, src, 0)
            except DiscoveryError:
                continue
            if isinstance(v, (list, tuple)) and len(v) >= 2:
                add(node, "module_sequence", f"name:{tgt}", len(v))

    # Literal loop and comprehension iterables with two or more elements.
    # The KEY is the level set, not the line: a dimension is a level set, so one
    # judgement covers every site that iterates the same levels.
    for node, it, _tgt in _iter_loops(src.tree):
        try:
            v = _resolve(it, src, 0)
        except DiscoveryError:
            continue
        if not isinstance(v, (list, tuple)) or len(v) < 2:
            continue
        if isinstance(it, ast.Name):
            key = f"name:{it.id}"
        elif isinstance(it, ast.Attribute):
            key = f"name:{it.attr}"
        else:
            key = "levels:" + hashlib.sha256(
                repr(list(v)).encode()).hexdigest()[:10]
        add(node, "loop_iterable", key, len(v), levels=v)

    # keyword arguments carrying two or more distinct literals across call sites
    kw_vals, kw_nodes = {}, {}
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Call):
            continue
        for kw in node.keywords:
            if kw.arg is None:
                continue
            try:
                v = _resolve(kw.value, src, 0)
            except DiscoveryError:
                if isinstance(kw.value, ast.Name):
                    v = f"<name:{kw.value.id}>"
                else:
                    continue
            kw_vals.setdefault(kw.arg, set()).add(repr(v))
            kw_nodes.setdefault(kw.arg, node)
    for arg, vals in kw_vals.items():
        if len(vals) >= 2:
            add(kw_nodes[arg], "keyword_grid", f"kw:{arg}", len(vals))

    # equality switches with two or more arms
    cmp_vals, cmp_nodes = {}, {}
    for node in ast.walk(src.tree):
        if not isinstance(node, ast.Compare) or not isinstance(node.left, ast.Name):
            continue
        for op, comp in zip(node.ops, node.comparators):
            if not isinstance(op, ast.Eq) or not isinstance(comp, ast.Constant):
                continue
            if isinstance(comp.value, bool) or comp.value is None:
                continue
            cmp_vals.setdefault(node.left.id, set()).add(repr(comp.value))
            cmp_nodes.setdefault(node.left.id, node)
    for var, vals in cmp_vals.items():
        if len(vals) >= 2:
            add(cmp_nodes[var], "comparison_switch", f"cmp:{var}", len(vals))

    # itertools.product calls: an explicit grid the space must cover
    for node in ast.walk(src.tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) \
                and node.func.attr == "product":
            add(node, "product_call", "", len(node.args))
    return found


# ===========================================================================
# The space
# ===========================================================================
class CandidateSpace:
    """The derived candidate space for one claim of one paper."""

    MATERIALISE_CAP = 200_000

    def __init__(self, paper: str, claim: str = "",
                 max_exclusion_share: float = 0.90):
        self.paper = paper
        self.claim = claim
        self.max_exclusion_share = float(max_exclusion_share)
        self.sources: list[Source] = []
        self.dimensions: list[Dimension] = []
        self.rules: list[Rule] = []
        self._dismissed: dict = {}
        self._built = False
        self._cells: list[Cell] = []
        self._strata: list[Cell] = []
        self._exclusions: list[tuple] = []
        self._unclaimed: list[Construct] = []
        self._n_product = 0

    # ---------------------------------------------------------------- sources
    def add_source(self, path, alias: str = "", audit: bool = True,
                   audit_off_reason: str = "") -> Source:
        """Parse a pipeline source and wire it into the resolution chain.

        `audit=False` reads levels from a file without scanning it for missed
        dimensions; it needs a reason, and that reason is printed in the report
        under limitation L5.
        """
        if not audit and len(audit_off_reason.strip()) < 20:
            raise UnderEnumerationError(
                f"add_source({Path(path).name!r}, audit=False) needs an "
                f"audit_off_reason of at least 20 characters. Turning the audit "
                f"off is how a space silently under-enumerates.")
        src = Source(path, audit=audit, alias=alias)
        if not audit:
            self._dismissed[f"__audit_off__{src.path}"] = audit_off_reason.strip()
        for s in self.sources:
            if s.path == src.path:
                raise DiscoveryError(f"source added twice: {src.path}")
        self.sources.append(src)
        for s in self.sources:
            s._peers = list(self.sources)
        return src

    # ------------------------------------------------------------- dimensions
    def add_dimension(self, name: str, *levelsets, role: str = "grid",
                      sort_key: Optional[Callable] = None) -> Dimension:
        """Declare a dimension from one or more DERIVED level sets.

        role="grid"    part of the product space the extremes range over.
        role="stratum" a reporting axis (year, country) held constant within a
                       comparison; extremes are reported per stratum.

        Passing a list, tuple, set, dict, range or string instead of a LevelSet
        raises HandWrittenSpaceError.
        """
        if role not in ("grid", "stratum"):
            raise CandidateSpaceError(f"role must be 'grid' or 'stratum', got {role!r}")
        if self._built:
            raise CandidateSpaceError("cannot add a dimension after build()")
        if not levelsets:
            raise DiscoveryError(f"dimension {name!r} was given no level sets")
        for ls in levelsets:
            if not isinstance(ls, LevelSet):
                raise HandWrittenSpaceError(
                    f"dimension {name!r} was given a {type(ls).__name__} where a "
                    f"derived LevelSet is required.\n"
                    f"    This module REFUSES to run on a hand-written candidate "
                    f"list. A list of levels typed by the author is exactly the "
                    f"defect it exists to remove: it is what lets a star through "
                    f"a base cell be published as a bound over the product "
                    f"space, and in this programme the true extreme has sat "
                    f"outside the published range every time it was checked.\n"
                    f"    Use an extractor -- module_literal, dict_keys, "
                    f"dict_items_where, for_loop_levels, keyword_literals, "
                    f"keyword_names, arg_default, off_level, function_level, "
                    f"assigned_subscript_keys, comparison_literals -- so the "
                    f"levels are read off the pipeline source; or data_derived() "
                    f"with a callable if they are computed from data.")
        merged = levelsets[0]
        for ls in levelsets[1:]:
            merged = merged + ls
        if sort_key is not None:
            merged = LevelSet(sorted(merged.levels, key=sort_key),
                              merged.provenance, merged.runtime_derived)
        if any(d.name == name for d in self.dimensions):
            raise CandidateSpaceError(f"dimension {name!r} declared twice")
        dim = Dimension(name, merged, role)
        self.dimensions.append(dim)
        return dim

    # ------------------------------------------------------------------ rules
    def exclude_when(self, name: str, predicate: Callable[[Cell], bool],
                     kind: str, reason: str) -> Rule:
        """Mark cells INADMISSIBLE where the combination is impossible.

        `kind` must come from EXCLUSION_KINDS. A reason that reads as a
        preference rather than an impossibility is refused.
        """
        if self._built:
            raise CandidateSpaceError("cannot add a rule after build()")
        rule = Rule(name, predicate, kind, reason)
        self.rules.append(rule)
        return rule

    def dismiss(self, key: str, reason: str) -> None:
        """Record that an audited construct is not a dimension, and why.

        `key` is a construct key ("name:COVS", "kw:btl_rate_mult", "cmp:conv")
        or "<filename>:<lineno>". Dismissals appear in the report so a reader
        can check each judgement.
        """
        if len(reason.strip()) < 15:
            raise UnderEnumerationError(
                f"dismissing {key!r} needs a reason of at least 15 characters")
        self._dismissed[key] = reason.strip()

    def dismiss_many(self, keys: Iterable[str], reason: str) -> None:
        """Dismiss several constructs that share one reason. The reason is
        recorded against each key, so the report still names every judgement."""
        keys = list(keys)
        if not keys:
            raise UnderEnumerationError("dismiss_many() was given no keys")
        for k in keys:
            self.dismiss(k, reason)

    # ------------------------------------------------------------------ build
    def build(self, strict: bool = True) -> "CandidateSpace":
        """Form the product, apply the rules, and audit for missed dimensions."""
        if self._built:
            return self
        if not self.sources:
            raise DiscoveryError(
                "no sources added; a candidate space must be derived from code")
        grid = [d for d in self.dimensions if d.role == "grid"]
        strata = [d for d in self.dimensions if d.role == "stratum"]
        if not grid:
            raise DiscoveryError("no grid dimensions declared")
        for d in self.dimensions:
            if len(d) == 0:
                raise DiscoveryError(f"dimension {d.name!r} has no levels")
            if not d.provenance:
                raise HandWrittenSpaceError(
                    f"dimension {d.name!r} carries no provenance")

        n_product = 1
        for d in grid:
            n_product *= len(d)
        self._n_product = n_product
        if n_product > self.MATERIALISE_CAP:
            raise SpaceTooLargeError(
                f"{self.paper}: the product is {n_product:,} cells, above the "
                f"{self.MATERIALISE_CAP:,} cap. Refusing to materialise it "
                f"rather than risk exhausting memory or silently truncating. "
                f"Move a dimension to role='stratum' and evaluate per stratum, "
                f"or raise CandidateSpace.MATERIALISE_CAP deliberately.")

        names = [d.name for d in grid]
        cells, exclusions = [], []
        for combo in itertools.product(*[d.levels for d in grid]):
            cell = Cell(zip(names, combo))
            hit = None
            for rule in self.rules:
                try:
                    bad = bool(rule.predicate(cell))
                except KeyError as exc:
                    raise InadmissibilityError(
                        f"rule {rule.name!r} referenced unknown dimension "
                        f"{exc}; declared grid dimensions are {names}") from exc
                if bad:
                    hit = rule
                    break
            if hit is None:
                cells.append(cell)
            else:
                hit.n_excluded += 1
                exclusions.append((cell, hit))
        self._cells, self._exclusions = cells, exclusions

        if not cells:
            raise InadmissibilityError(
                f"{self.paper}: every one of the {n_product} cells was excluded. "
                f"The rules are wrong, or the space is.")
        share = 1.0 - len(cells) / n_product
        if share > self.max_exclusion_share:
            worst = max(self.rules, key=lambda r: r.n_excluded)
            raise InadmissibilityError(
                f"{self.paper}: the rules exclude {share:.1%} of the product "
                f"({n_product - len(cells)} of {n_product}), above the "
                f"{self.max_exclusion_share:.0%} ceiling; {worst.name!r} alone "
                f"excludes {worst.n_excluded}. Excluding nearly everything is "
                f"how a base cell gets dressed up as a space. Widen the rules "
                f"or raise max_exclusion_share deliberately.")

        if strata:
            snames = [d.name for d in strata]
            self._strata = [Cell(zip(snames, combo)) for combo in
                            itertools.product(*[d.levels for d in strata])]
        else:
            self._strata = []

        # ---- the anti-under-enumeration audit
        claimed = set()
        for d in self.dimensions:
            for p in d.provenance:
                claimed.add((p.file, p.lineno))
                if p.key:
                    claimed.add((p.file, p.key))
        # Group every found construct by its LEVEL SET, then decide once per
        # group. A group is settled if any of its sites is claimed by a
        # dimension, or if its key or any of its site lines was dismissed.
        by_key: dict = {}
        for src in self.sources:
            if not src.audit:
                continue
            for c in _scan_constructs(src):
                gk = (c.file, c.key)
                if gk in by_key:
                    by_key[gk].sites.append(c.lineno)
                else:
                    by_key[gk] = c
        unclaimed = []
        for (fpath, key), c in by_key.items():
            if (fpath, key) in claimed:
                continue
            if any((fpath, ln) in claimed for ln in c.sites):
                continue
            if key in self._dismissed:
                continue
            if any(f"{Path(fpath).name}:{ln}" in self._dismissed
                   for ln in c.sites):
                continue
            unclaimed.append(c)
        self._unclaimed = unclaimed
        if unclaimed and strict:
            listing = "\n".join("      " + c.line() for c in unclaimed[:40])
            more = (f"\n      ... and {len(unclaimed) - 40} more"
                    if len(unclaimed) > 40 else "")
            raise UnderEnumerationError(
                f"{self.paper}: {len(unclaimed)} varying construct(s) in the "
                f"audited sources are claimed by no dimension. Each is a "
                f"candidate dimension this space may be missing, and an "
                f"under-enumerated space published as a bound is the defect:\n"
                f"{listing}{more}\n"
                f"    Claim each with an extractor, or dismiss it by key with a "
                f"reason:  space.dismiss('name:FOO', 'why this is not a "
                f"specification choice')")
        self._built = True
        return self

    # ------------------------------------------------------------------ views
    @property
    def cells(self) -> list:
        self._require_built()
        return list(self._cells)

    @property
    def strata(self) -> list:
        self._require_built()
        return list(self._strata)

    def _require_built(self):
        if not self._built:
            raise CandidateSpaceError("call build() before using the space")

    def counts(self) -> dict:
        self._require_built()
        return {"n_product": self._n_product,
                "n_admissible": len(self._cells),
                "n_inadmissible": len(self._exclusions),
                "n_strata": len(self._strata) or 1,
                "n_admissible_x_strata": len(self._cells) * (len(self._strata) or 1),
                "n_star_cells": self.n_star_cells()}

    def n_star_cells(self) -> int:
        """Cells a one-at-a-time star through any base cell can reach."""
        grid = [d for d in self.dimensions if d.role == "grid"]
        return 1 + sum(len(d) - 1 for d in grid)

    def exclusions(self, limit: Optional[int] = None) -> list:
        """Every inadmissible cell with the rule and reason that excluded it."""
        self._require_built()
        out = [{"cell": c.to_json(), "cell_label": c.label(),
                "rule": r.name, "kind": r.kind, "reason": r.reason}
               for c, r in self._exclusions]
        return out if limit is None else out[:limit]

    # ------------------------------------------------------------- evaluation
    def _inert_dimensions(self, values: dict) -> list:
        """Dimensions that never change the statistic, holding the rest fixed.

        Compares cells pairwise within each group of otherwise-identical cells,
        so a dimension counts as live the moment ONE such comparison moves. That
        is deliberately the weakest possible test: anything it flags really is
        never read, on any cell, at any level.
        """
        out = []
        live = [d.name for d in self.dimensions if d.role == "grid"]
        for dim in live:
            seen, groups = set(), {}
            for cell, v in values.items():
                seen.add(repr(cell.as_dict().get(dim)))
                rest = tuple(sorted((k, repr(x)) for k, x in cell.items()
                                    if k != dim))
                groups.setdefault(rest, set()).add(v)
            # A dimension that takes one level in the evaluated cells cannot be
            # tested this way: there is nothing to compare it against.
            if len(seen) < 2:
                continue
            if all(len(vs) <= 1 for vs in groups.values()):
                out.append(dim)
        return out

    def extremes(self, statistic: Callable[[Cell], Optional[float]],
                 stratum: Optional[Cell] = None,
                 min_coverage: float = 0.5,
                 inert_ok: Optional[dict] = None,
                 keep_values: bool = True) -> "ExtremeResult":
        """Evaluate `statistic` over every admissible cell; return true extremes.

        `statistic(cell)` returns a float, or None / raises SkipCell(reason) when
        the cell is not computable ON THE DATA -- a data gap, not an
        admissibility judgement. Skipped cells are counted and their reasons
        reported; if coverage falls below `min_coverage` the result is refused,
        because extremes over a fraction of the space are the defect again.
        """
        self._require_built()
        cells = self._cells
        values, skipped = {}, {}
        for c in cells:
            probe = c.merge(stratum) if stratum is not None else c
            try:
                v = statistic(probe)
            except SkipCell as s:
                skipped[c] = s.reason
                continue
            if v is None:
                skipped[c] = "statistic returned None"
                continue
            try:
                fv = float(v)
            except (TypeError, ValueError):
                raise CandidateSpaceError(
                    f"statistic returned {v!r} (not a number) at cell "
                    f"{c.label()}") from None
            if fv != fv or fv in (float("inf"), float("-inf")):
                skipped[c] = f"statistic returned {fv}"
                continue
            values[c] = fv
        n_eval = len(values)
        if n_eval == 0:
            raise CoverageError(
                f"{self.paper}: the statistic was computable on 0 of "
                f"{len(cells)} admissible cells; nothing is bounded. First "
                f"reasons: {list(skipped.values())[:3]}")
        cov = n_eval / len(cells)
        if cov < min_coverage:
            top = {}
            for r in skipped.values():
                top[r] = top.get(r, 0) + 1
            worst = sorted(top.items(), key=lambda kv: -kv[1])[:4]
            raise CoverageError(
                f"{self.paper}: the statistic was computable on only {n_eval} of "
                f"{len(cells)} admissible cells ({cov:.1%}, floor "
                f"{min_coverage:.0%}). Extremes over a fraction of the space are "
                f"not bounds over the space. Commonest reasons: {worst}")
        inert = self._inert_dimensions(values)
        unclaimed = [d for d in inert if d not in (inert_ok or {})]
        if unclaimed:
            raise InertDimensionError(
                f"{self.paper}: dimension(s) {', '.join(unclaimed)} never move "
                f"the statistic anywhere in the space. Either the statistic does "
                f"not read the level (a bug that silently shrinks the space, as "
                f"UK-22's dead 'tier_A_only' comparison did) or the statistic "
                f"genuinely does not depend on it (a real finding, as UK-26's "
                f"degenerate four-cell space was). Check which, then pass "
                f"inert_ok={{'{unclaimed[0]}': 'why'}} to acknowledge the second.")

        min_cell = min(values, key=lambda c: values[c])
        max_cell = max(values, key=lambda c: values[c])
        _trace_extremes(self.paper, values[min_cell], min_cell,
                        values[max_cell], max_cell)
        return ExtremeResult(
            space=self, stratum=stratum,
            min_value=values[min_cell], min_cell=min_cell,
            max_value=values[max_cell], max_cell=max_cell,
            n_evaluated=n_eval, n_admissible=len(cells),
            n_product=self._n_product, n_skipped=len(skipped),
            skipped_reasons=_tally(skipped.values()),
            values=dict(values) if keep_values else {})

    def extremes_by_stratum(self, statistic, **kw) -> dict:
        """`extremes` once per stratum. Returns {stratum Cell: ExtremeResult}."""
        self._require_built()
        if not self._strata:
            return {Cell({}): self.extremes(statistic, **kw)}
        out = {}
        for s in self._strata:
            try:
                out[s] = self.extremes(statistic, stratum=s, **kw)
            except CoverageError:
                continue
        if not out:
            raise CoverageError(
                f"{self.paper}: no stratum had enough computable cells")
        return out

    # ---------------------------------------------------------------- reports
    def summary(self) -> str:
        self._require_built()
        c = self.counts()
        L = [f"CANDIDATE SPACE  {self.paper}"
             + (f"  --  {self.claim}" if self.claim else ""),
             f"derived by candidate_space.py v{VERSION}; levels read off the "
             f"pipeline source, not supplied", "=" * 78, "", "SOURCES INSPECTED"]
        for s in self.sources:
            flag = "audited" if s.audit else "LEVELS ONLY, NOT AUDITED (L5)"
            L.append(f"  {s.path}")
            L.append(f"      sha256 {s.sha256[:16]}  {len(s.lines)} lines  [{flag}]")
            if not s.audit:
                L.append(f"      reason: "
                         f"{self._dismissed.get('__audit_off__' + str(s.path), '')}")
        L += ["", "DIMENSIONS DISCOVERED"]
        for d in self.dimensions:
            tag = "stratum" if d.role == "stratum" else "grid"
            rt = "  [runtime-derived, L3]" if d.runtime_derived else ""
            L.append(f"  {d.name}  ({len(d)} levels, {tag}){rt}")
            L.append(f"      levels: {[_short(x, 26) for x in d.levels]}")
            for p in d.provenance[:4]:
                L.append(f"      from  {p.line()}")
            if len(d.provenance) > 4:
                L.append(f"      from  ... and {len(d.provenance) - 4} further "
                         f"call sites")
        L += ["", "ADMISSIBILITY"]
        L.append(f"  full product over grid dimensions      {c['n_product']:>10,}")
        for r in self.rules:
            L.append(f"  - {r.name} [{r.kind}]{'':<4}{r.n_excluded:>10,} excluded")
            L.append(f"        {r.reason}")
        L.append(f"  = ADMISSIBLE CELLS                     {c['n_admissible']:>10,}")
        if self._strata:
            L.append(f"  x strata ({c['n_strata']})"
                     f"{'':<26}{c['n_admissible_x_strata']:>10,} cell-strata")
        star = c["n_star_cells"]
        L += ["", "WHY THIS MATTERS FOR THIS CLAIM",
              f"  a one-at-a-time star through any base cell reaches {star} of "
              f"{c['n_admissible']:,} admissible cells "
              f"({star / c['n_admissible']:.2%}).",
              "  extremes read off that star are not bounds over the space."]
        if self._unclaimed:
            L += ["", f"UNCLAIMED VARYING CONSTRUCTS ({len(self._unclaimed)}) "
                      f"-- build(strict=False) was used"]
            for u in self._unclaimed[:20]:
                L.append("  ! " + u.line())
        if self._dismissed:
            L += ["", "DISMISSED CONSTRUCTS (judged not to be dimensions)"]
            for k, v in sorted(self._dismissed.items()):
                if k.startswith("__audit_off__"):
                    continue
                L.append(f"  {k}: {v}")
        L += ["", self.limitations()]
        return "\n".join(L)

    def limitations(self) -> str:
        n_un = sum(1 for s in self.sources if not s.audit)
        n_rt = sum(1 for d in self.dimensions if d.runtime_derived)
        L = ["WHAT THIS COUNT CANNOT SEE",
             "  This space is a LOWER BOUND on the true specification space.",
             ""]
        for tag, txt in LIMITATIONS:
            L.append(f"  {tag}  {txt}")
        L += ["",
              f"  applicable here: {len(self.sources)} source(s) parsed, "
              f"{n_un} not audited (L5), {n_rt} runtime-derived dimension(s) (L3)."]
        return "\n".join(L)

    def to_json(self) -> dict:
        self._require_built()
        return {
            "tool": "candidate_space.py", "version": VERSION,
            "paper": self.paper, "claim": self.claim,
            "sources": [s.to_json() for s in self.sources],
            "dimensions": [d.to_json() for d in self.dimensions],
            "rules": [r.to_json() for r in self.rules],
            "counts": self.counts(),
            "dismissed": {k: v for k, v in self._dismissed.items()
                          if not k.startswith("__audit_off__")},
            "audit_off_reasons": {k.replace("__audit_off__", ""): v
                                  for k, v in self._dismissed.items()
                                  if k.startswith("__audit_off__")},
            "unclaimed_constructs": [u.to_json() for u in self._unclaimed],
            "limitations": {t: x for t, x in LIMITATIONS},
        }


def _tally(reasons) -> dict:
    out = {}
    for r in reasons:
        out[r] = out.get(r, 0) + 1
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))


# ===========================================================================
# Results. Every reported extreme carries its winning cell.
# ===========================================================================
class ExtremeResult:
    """True minimum and maximum over the admissible cells, with winning cells."""

    def __init__(self, space, stratum, min_value, min_cell, max_value, max_cell,
                 n_evaluated, n_admissible, n_product, n_skipped,
                 skipped_reasons, values):
        self.space = space
        self.stratum = stratum
        self.min_value = min_value
        self.min_cell = min_cell
        self.max_value = max_value
        self.max_cell = max_cell
        self.n_evaluated = n_evaluated
        self.n_admissible = n_admissible
        self.n_product = n_product
        self.n_skipped = n_skipped
        self.skipped_reasons = skipped_reasons
        self.values = values

    # -- the least-favourable cut, named for what protocol v2 asks of it -----
    def least_favourable(self, direction: str = "min"):
        """(value, cell) at the least-favourable admissible cut.

        `direction` says which end is unfavourable to the claim: "min" when the
        claim is that a quantity is large, "max" when it is that a quantity is
        small. Returning the pair, never the number alone, is deliberate.
        """
        if direction == "min":
            return self.min_value, self.min_cell
        if direction == "max":
            return self.max_value, self.max_cell
        raise CandidateSpaceError("direction must be 'min' or 'max'")

    def claims(self) -> list:
        """Machine-readable claims. Structurally incapable of a bare extreme:
        every entry carries the winning cell that produced it."""
        base = {"paper": self.space.paper, "claim": self.space.claim,
                "n_cells_evaluated": self.n_evaluated,
                "n_cells_admissible": self.n_admissible,
                "n_cells_in_product": self.n_product,
                "n_cells_skipped": self.n_skipped,
                "derived_by": f"candidate_space.py v{VERSION}"}
        if self.stratum is not None and len(self.stratum.as_dict()):
            base["stratum"] = self.stratum.to_json()
        return [
            dict(base, extreme="minimum", value=self.min_value,
                 winning_cell=self.min_cell.to_json(),
                 winning_cell_label=self.min_cell.label()),
            dict(base, extreme="maximum", value=self.max_value,
                 winning_cell=self.max_cell.to_json(),
                 winning_cell_label=self.max_cell.label()),
        ]

    def star_comparison(self, base_cell) -> dict:
        """What a one-at-a-time star through `base_cell` would have reported.

        This is the defect, measured. Returns the star's range, the true range,
        and whether the true extreme sits OUTSIDE what the star would publish.
        """
        if not self.values:
            raise CandidateSpaceError(
                "star_comparison needs the per-cell values; call extremes() "
                "with keep_values=True")
        if isinstance(base_cell, dict):
            base_cell = Cell(base_cell)
        if base_cell not in self.values:
            raise CandidateSpaceError(
                f"the base cell is not an evaluated admissible cell: "
                f"{base_cell.label()}")
        bd = base_cell.as_dict()
        star = {}
        for c, v in self.values.items():
            d = c.as_dict()
            if sum(1 for k in bd if d.get(k) != bd[k]) <= 1:
                star[c] = v
        s_min_cell = min(star, key=lambda c: star[c])
        s_max_cell = max(star, key=lambda c: star[c])
        s_lo, s_hi = star[s_min_cell], star[s_max_cell]
        return {
            "base_cell": base_cell.label(),
            "n_star_cells_evaluated": len(star),
            "n_product_cells_evaluated": self.n_evaluated,
            "star_share_of_space": len(star) / self.n_evaluated,
            "star_min": s_lo, "star_min_cell": s_min_cell.label(),
            "star_max": s_hi, "star_max_cell": s_max_cell.label(),
            "true_min": self.min_value, "true_min_cell": self.min_cell.label(),
            "true_max": self.max_value, "true_max_cell": self.max_cell.label(),
            "true_min_outside_star": self.min_value < s_lo,
            "true_max_outside_star": self.max_value > s_hi,
            "min_understated_by": s_lo - self.min_value,
            "max_understated_by": self.max_value - s_hi,
        }

    def report(self, title: str = "", direction: str = "min",
               base_cell=None) -> str:
        L = []
        head = title or (f"{self.space.paper} {self.space.claim}".strip()
                         or "extremes over the derived candidate space")
        L.append(head)
        if self.stratum is not None and len(self.stratum.as_dict()):
            L.append(f"stratum: {self.stratum.label()}")
        L.append("-" * max(28, len(head)))
        L.append(f"  MINIMUM  {self.min_value:.6g}")
        L.append(f"      winning cell:  {self.min_cell.label()}")
        L.append(f"  MAXIMUM  {self.max_value:.6g}")
        L.append(f"      winning cell:  {self.max_cell.label()}")
        lf_v, lf_c = self.least_favourable(direction)
        L.append(f"  LEAST-FAVOURABLE ({direction})  {lf_v:.6g}")
        L.append(f"      winning cell:  {lf_c.label()}")
        L.append(f"  cells evaluated {self.n_evaluated:,} of "
                 f"{self.n_admissible:,} admissible "
                 f"({self.n_product:,} in the full product; "
                 f"{self.n_skipped:,} not computable on the data)")
        if self.skipped_reasons:
            for r, n in list(self.skipped_reasons.items())[:3]:
                L.append(f"      skipped x{n}: {r}")
        if base_cell is not None:
            s = self.star_comparison(base_cell)
            L += ["", "  ONE-AT-A-TIME STAR THROUGH THE BASE CELL, FOR COMPARISON",
                  f"      base cell: {s['base_cell']}",
                  f"      star touches {s['n_star_cells_evaluated']} of "
                  f"{s['n_product_cells_evaluated']} evaluated cells "
                  f"({s['star_share_of_space']:.2%})",
                  f"      star range   [{s['star_min']:.6g}, {s['star_max']:.6g}]",
                  f"      TRUE range   [{s['true_min']:.6g}, {s['true_max']:.6g}]"]
            if s["true_min_outside_star"]:
                L.append(f"      *** the true minimum lies OUTSIDE the star, "
                         f"lower by {s['min_understated_by']:.6g}")
                L.append(f"          at {s['true_min_cell']}")
            if s["true_max_outside_star"]:
                L.append(f"      *** the true maximum lies OUTSIDE the star, "
                         f"higher by {s['max_understated_by']:.6g}")
                L.append(f"          at {s['true_max_cell']}")
            if not (s["true_min_outside_star"] or s["true_max_outside_star"]):
                L.append("      the star happened to contain both extremes here; "
                         "that is luck, not a bound.")
        return "\n".join(L)

    def to_json(self, base_cell=None) -> dict:
        d = {"claims": self.claims(),
             "min": {"value": self.min_value,
                     "winning_cell": self.min_cell.to_json(),
                     "winning_cell_label": self.min_cell.label()},
             "max": {"value": self.max_value,
                     "winning_cell": self.max_cell.to_json(),
                     "winning_cell_label": self.max_cell.label()},
             "n_cells_evaluated": self.n_evaluated,
             "n_cells_admissible": self.n_admissible,
             "n_cells_in_product": self.n_product,
             "n_cells_skipped": self.n_skipped,
             "skipped_reasons": self.skipped_reasons}
        if base_cell is not None:
            d["star_comparison"] = self.star_comparison(base_cell)
        return d

    def __repr__(self):
        return (f"<ExtremeResult min={self.min_value:.6g} @ "
                f"{self.min_cell.label()} | max={self.max_value:.6g} @ "
                f"{self.max_cell.label()} | n={self.n_evaluated}>")


# ===========================================================================
# The refusal, reachable directly so it can be quoted.
# ===========================================================================
def from_list(*_args, **_kw):
    """Always raises. There is no supported path from a list to a space."""
    raise HandWrittenSpaceError(
        "candidate_space has no from_list(). A hand-written candidate list is "
        "the defect: it is what lets a star through a base cell be published as "
        "a bound over the product space. Derive the levels from the pipeline "
        "source with an extractor, or from data with data_derived().")


def _selftest() -> int:
    """Small end-to-end check on this module's own machinery."""
    import tempfile
    demo = '''
WINDOWS = ["w3", "w5", "w7"]
CLUSTERS = ["firm", "region", "firm_region"]
TRIMS = {0.0: "none", 0.01: "p1", 0.05: "p5"}

def estimate(window="w5", cluster="firm", trim=0.0, weights=None):
    pass

for w in ["w3", "w5", "w7"]:
    estimate(window=w)
'''
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "demo_pipeline.py"
        p.write_text(demo)
        sp = CandidateSpace(paper="SELFTEST", claim="demo")
        s = sp.add_source(p, alias="demo")
        sp.add_dimension("D_window", module_literal(s, "WINDOWS"))
        sp.add_dimension("D_cluster", module_literal(s, "CLUSTERS"))
        sp.add_dimension("D_trim", dict_keys(s, "TRIMS"))
        sp.add_dimension("D_weights", off_level(
            "unweighted", arg_default(s, "estimate", "weights")))
        # the audit finds the loop at line 9 and refuses to build until it is
        # either claimed or dismissed with a reason -- that is the whole guard
        try:
            sp.build()
        except UnderEnumerationError as exc:
            assert "demo_pipeline.py:9" in str(exc), exc
        else:
            raise AssertionError("the under-enumeration audit did not fire")
        sp.dismiss("demo_pipeline.py:9",
                   "this loop iterates the same WINDOWS levels already claimed "
                   "by D_window; it is not a further dimension")
        sp.exclude_when(
            "region_cluster_needs_trim", lambda c: False, kind="degenerate",
            reason="placeholder rule that excludes nothing; present to exercise "
                   "the rule machinery in the self-test")
        sp.build()
        assert sp.counts()["n_product"] == 27, sp.counts()
        assert sp.counts()["n_admissible"] == 27
        assert sp.n_star_cells() == 1 + 2 + 2 + 2 + 0 == 7

        def stat(cell):
            return {"w3": 1.0, "w5": 2.0, "w7": 3.0}[cell["D_window"]] \
                + {"firm": 0.0, "region": -0.7, "firm_region": 0.1}[cell["D_cluster"]] \
                - float(cell["D_trim"])
        res = sp.extremes(stat)
        assert abs(res.min_value - (1.0 - 0.7 - 0.05)) < 1e-12, res.min_value
        base = Cell({"D_window": "w5", "D_cluster": "firm", "D_trim": 0.0,
                     "D_weights": "unweighted"})
        sc = res.star_comparison(base)
        assert sc["true_min_outside_star"], sc
        for bad in (["a", "b"], ("a",), {"a"}, "ab", range(3)):
            try:
                sp2 = CandidateSpace("X")
                sp2.add_source(p)
                sp2.add_dimension("D", bad)
            except HandWrittenSpaceError:
                pass
            else:
                raise AssertionError(f"a {type(bad).__name__} was accepted")
        for bad_reason, why in [
                ("this corner is unfavourable to the headline", "preference"),
                ("the estimate here is implausible so we drop it", "preference"),
                ("too short", "under-length")]:
            try:
                Rule("bad", lambda c: True, "degenerate", bad_reason)
            except InadmissibilityError:
                pass
            else:
                raise AssertionError(f"a {why} exclusion was accepted")
        try:
            Rule("bad", lambda c: True, "it_looked_odd",
                 "a kind outside the closed vocabulary must be refused outright")
        except InadmissibilityError:
            pass
        else:
            raise AssertionError("an out-of-vocabulary exclusion kind was accepted")
        try:
            from_list(["a", "b"])
        except HandWrittenSpaceError:
            pass
        else:
            raise AssertionError("from_list() did not refuse")

        # ---- the remaining extractors and the evaluation guards ------------
        demo2 = '''
CFG = {}
CFG["horizon"] = [1, 3, 6]
COLS = {"a": "level series", "b": "growth series", "c": "level series"}

def fit(frame, weights=None, alpha=0.5):
    frame["resid_raw"] = 0
    frame["resid_std"] = 0

def winsor(x):
    pass

def route(mode):
    if mode == "iv":
        return 1
    if mode == "ols":
        return 2

fit(None, alpha=0.1)
fit(None, alpha=0.9)
'''
        p2 = Path(td) / "demo_two.py"
        p2.write_text(demo2)
        sp3 = CandidateSpace(paper="SELFTEST2")
        s2 = sp3.add_source(p2, alias="two")
        sp3.add_dimension("D_h", subscript_assign(s2, "CFG", "horizon"))
        sp3.add_dimension("D_col", dict_items_where(
            s2, "COLS", lambda k, v: "level" in v, why="level series only"))
        sp3.add_dimension("D_colname", dict_values(s2, "COLS", keys=["b"]))
        sp3.add_dimension("D_alpha", keyword_literals(s2, "alpha"))
        sp3.add_dimension("D_mode", comparison_literals(s2, "mode"))
        sp3.add_dimension("D_resid", assigned_subscript_keys(s2, within="fit"))
        sp3.add_dimension("D_est", function_level("winsorised", s2, "winsor"))
        sp3.add_dimension("D_boot", data_derived(
            lambda: [10, 20], arg_default(s2, "fit", "weights"),
            "block lengths computed from the observed panel length"))
        sp3.build(strict=False)
        assert [d.name for d in sp3.dimensions if d.runtime_derived] == ["D_boot"]
        assert "runtime-derived" in sp3.summary()
        assert sp3.counts()["n_product"] == 3 * 2 * 1 * 2 * 2 * 2 * 1 * 2
        json.dumps(sp3.to_json())

        # a statistic that skips most cells must refuse to bound anything
        def mostly_skips(cell):
            if cell["D_h"] != 1:
                raise SkipCell("horizon not available in this demo")
            return 1.0
        try:
            sp3.extremes(mostly_skips)
        except CoverageError:
            pass
        else:
            raise AssertionError("a statistic covering a third of the space "
                                 "was accepted")
        r3 = sp3.extremes(mostly_skips, min_coverage=0.2)
        assert r3.n_skipped and r3.skipped_reasons
        json.dumps(r3.to_json())
        try:
            sp3.extremes(lambda cell: "not a number")
        except CandidateSpaceError:
            pass
        else:
            raise AssertionError("a non-numeric statistic was accepted")

        # off_level must refuse an anchor that is not a sentinel
        try:
            off_level("none", arg_default(s2, "fit", "alpha"))
        except DiscoveryError:
            pass
        else:
            raise AssertionError("off_level() accepted a non-sentinel anchor")
        # data_derived must refuse a list where a callable belongs
        try:
            data_derived([1, 2], arg_default(s2, "fit", "weights"),
                         "a list smuggled in where a callable belongs")
        except HandWrittenSpaceError:
            pass
        else:
            raise AssertionError("data_derived() accepted a list")
        # the materialisation cap must raise rather than exhaust memory
        sp4 = CandidateSpace(paper="SELFTEST3")
        sp4.MATERIALISE_CAP = 10
        s4 = sp4.add_source(p2, alias="four")
        sp4.add_dimension("D_h", subscript_assign(s4, "CFG", "horizon"))
        sp4.add_dimension("D_a", keyword_literals(s4, "alpha"))
        sp4.add_dimension("D_m", comparison_literals(s4, "mode"))
        sp4.add_dimension("D_r", assigned_subscript_keys(s4, within="fit"))
        try:
            sp4.build(strict=False)
        except SpaceTooLargeError:
            pass
        else:
            raise AssertionError("the materialisation cap did not fire")
    print("candidate_space self-test: PASS")
    return 0


if __name__ == "__main__":
    import sys as _sys
    if "--selftest" in _sys.argv:
        raise SystemExit(_selftest())
    print(__doc__)
