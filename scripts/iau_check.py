#!/usr/bin/env python3
"""Compare IAU's current 24-hour records with ours and report differences.

    python scripts/iau_check.py                 # fetch iau-ultramarathon.org
    python scripts/iau_check.py saved_page.html # or use a saved copy

Nothing is changed automatically: the report lists what to add to
data/marks.py. Exit code 1 means there are differences to review.
"""
import importlib.util
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://iau-ultramarathon.org/iau-records.html"
WANT = {"24 hours women": "W", "24 hours men": "M"}
# IAU's tables show Sorokin's 2021 mark as 309.339; the race result, which we use, is 309.399.
KNOWN = {("M", "35"): 309.339}


class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.row, self.cell, self.depth = [], None, None, 0

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(re.sub(r"\s+", " ", "".join(self.cell)).strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            if any(self.row):
                self.tables[-1].append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def num(s):
    """IAU mixes '436.371', '369,749', '1.036,800' and '1045.519'."""
    s = s.strip()
    if re.fullmatch(r"\d{1,3}\.\d{3},\d+", s):          # 1.036,800
        s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def iau_records(html):
    p = Tables()
    p.feed(html)
    out = {}
    for t in p.tables:
        if not t or t[0][0].lower().strip(" *") not in WANT:
            continue
        sex = WANT[t[0][0].lower().strip(" *")]
        for row in t[1:]:
            if len(row) < 9 or not row[2]:
                continue
            cat = row[0]
            if re.fullmatch(r"\d+", cat):
                c = cat
            elif re.search(r"WR|WBP", cat):
                c = "overall"
            else:
                continue        # headings and continental records
            out[(sex, c)] = dict(mark=num(row[2]), raw=row[2], athlete=row[3], country=row[4],
                                 venue=row[6], date=row[8], status=row[1])
    return out


def ours():
    spec = importlib.util.spec_from_file_location("d", ROOT / "data" / "marks.py")
    d = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(d)
    best = {}
    for m in d.M:
        for c in m["cats"]:
            k = (m["sex"], c)
            if k not in best or m["km"] > best[k][0]:
                best[k] = (m["km"], d.A[m["a"]][0])
    return best


def main():
    html = Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else \
        urllib.request.urlopen(URL, timeout=30).read().decode("utf-8", "replace")
    m = re.search(r"IAU Records \(updated on (.{0,300}?)\)", html)
    upd = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|&nbsp;", " ", m[1])).strip() if m else "(date not found)"
    print(f"IAU records page: updated {upd}\n")
    iau, mine = iau_records(html), ours()
    if not iau:
        print("Could not find the 24-hour tables; the page layout may have changed.")
        return 2
    diffs = 0
    for k in sorted(iau, key=lambda k: (k[0], k[1] != "overall", k[1].zfill(3))):
        r, o = iau[k], mine.get(k)
        if r["mark"] is None:
            print(f"? {k}: could not read mark {r['raw']!r}"); diffs += 1
        elif KNOWN.get(k) == r["mark"] or (o and abs(o[0] - r["mark"]) <= 0.002):
            continue
        else:
            diffs += 1
            print(f"NEW  {k[0]}{'' if k[1] == 'overall' else k[1]} ({r['status']}): IAU has {r['mark']:.3f} km "
                  f"{r['athlete']} ({r['country']}), {r['venue']}, {r['date']} - ours: "
                  f"{f'{o[0]:.3f} km {o[1]}' if o else 'none'}")
    for k in sorted(set(mine) - set(iau)):
        print(f"ONLY OURS {k}: {mine[k][0]:.3f} km {mine[k][1]}"); diffs += 1
    print(f"\n{diffs} difference(s).")
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
