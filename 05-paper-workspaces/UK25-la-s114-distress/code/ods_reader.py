"""Minimal stdlib ODS reader (odfpy is not installed in the shared venv).

Parses content.xml from an .ods zip and returns sheets as lists of row lists.
Handles number-columns-repeated / number-rows-repeated, caps pathological
repeat counts, and reads office:value for floats where present.
"""
import zipfile
import xml.etree.ElementTree as ET

NS = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
}
MAX_REPEAT = 64  # cap column/row repeats (trailing padding can claim 16k cols)
MAX_COLS = 1024


def _cell_value(cell):
    vt = cell.get(f"{{{NS['office']}}}value-type")
    if vt in ("float", "currency", "percentage"):
        v = cell.get(f"{{{NS['office']}}}value")
        try:
            return float(v)
        except (TypeError, ValueError):
            pass
    texts = []
    for p in cell.findall(f"{{{NS['text']}}}p"):
        texts.append("".join(p.itertext()))
    s = "\n".join(texts).strip()
    return s if s else None


def list_sheets(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("content.xml"))
    return [t.get(f"{{{NS['table']}}}name")
            for t in root.iter(f"{{{NS['table']}}}table")]


def read_ods(path, sheet=None, max_rows=100000):
    """Return {sheet_name: rows} or rows for one sheet. rows = list[list]."""
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("content.xml"))
    out = {}
    for t in root.iter(f"{{{NS['table']}}}table"):
        name = t.get(f"{{{NS['table']}}}name")
        if sheet is not None and name != sheet:
            continue
        rows = []
        for tr in t.iter(f"{{{NS['table']}}}table-row"):
            rrep = int(tr.get(f"{{{NS['table']}}}number-rows-repeated", 1))
            row = []
            for tc in tr:
                if not tc.tag.endswith("}table-cell") and \
                   not tc.tag.endswith("}covered-table-cell"):
                    continue
                crep = int(tc.get(f"{{{NS['table']}}}number-columns-repeated", 1))
                val = None
                if tc.tag.endswith("}table-cell"):
                    val = _cell_value(tc)
                crep = min(crep, MAX_REPEAT) if val is None else crep
                for _ in range(min(crep, MAX_COLS - len(row))):
                    row.append(val)
                if len(row) >= MAX_COLS:
                    break
            while row and row[-1] is None:
                row.pop()
            rrep = min(rrep, MAX_REPEAT) if not row else rrep
            for _ in range(rrep):
                rows.append(list(row))
                if len(rows) >= max_rows:
                    break
            if len(rows) >= max_rows:
                break
        while rows and not rows[-1]:
            rows.pop()
        out[name] = rows
        if sheet is not None:
            return rows
    if sheet is not None:
        raise KeyError(f"sheet {sheet!r} not found in {path}")
    return out
