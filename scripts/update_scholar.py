"""Fetch citation stats from Google Scholar and write data/scholar.json.
Run by .github/workflows/scholar.yml once a day. Keeps the old file if Scholar blocks the request."""
import datetime, json, os, sys
SCHOLAR_ID = "npRM7lYAAAAJ"
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "scholar.json")
try:
    from scholarly import scholarly
    a = scholarly.fill(scholarly.search_author_id(SCHOLAR_ID), sections=["indices"])
    d = {"citations": int(a["citedby"]), "h_index": int(a["hindex"]), "i10_index": int(a["i10index"]),
         "updated": datetime.date.today().isoformat()}
except Exception as e:  # blocked or changed: keep previous numbers
    print("scholar fetch failed:", e)
    sys.exit(0)
old = json.load(open(OUT)) if os.path.exists(OUT) else {}
if {k: old.get(k) for k in ("citations", "h_index", "i10_index")} == {k: d[k] for k in ("citations", "h_index", "i10_index")}:
    print("no change"); sys.exit(0)
json.dump(d, open(OUT, "w"))
print("updated", d)
