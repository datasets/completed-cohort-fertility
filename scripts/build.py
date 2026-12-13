#!/usr/bin/env python3
"""Build data/ from the Human Fertility Database cohort series (via Our World in Data) in archive/,
with the UN World Population Prospects period fertility rate in the year each cohort turned 30.

The UN series is read from the live Core dataset world-population-prospects (or a local CSV path given
as the first argument) and the values used are kept in archive/wpp-fertility-rate.csv.
"""
import csv, io, sys, urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCH, OUT = ROOT / "archive", ROOT / "data"
WPP_URL = "https://datahub.io/core/world-population-prospects/_r/-/data/population-indicators.csv"
CHART = [("USA", "united_states"), ("FRA", "france"), ("SWE", "sweden"), ("JPN", "japan"), ("ITA", "italy"), ("ESP", "spain")]
CHART_FROM = 1930


def write(name, fields, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


cohort = list(csv.DictReader(open(ARCH / "owid-cohort-fertility-rate.csv")))
assert list(cohort[0]) == ["entity", "code", "year", "ccf__birth_order_total"], list(cohort[0])
codes = {r["code"] for r in cohort if r["code"] and not r["code"].startswith("OWID_")}

# UN period fertility: refresh the archived subset from Core if asked, else use the archive.
wpp_file = ARCH / "wpp-fertility-rate.csv"
if len(sys.argv) > 1:
    src = sys.argv[1]
    text = Path(src).read_text() if Path(src).exists() else urllib.request.urlopen(src if src.startswith("http") else WPP_URL).read().decode()
    keep = [dict(iso3=r["iso3"], year=r["year"], fertility_rate=r["fertility_rate"]) for r in csv.DictReader(io.StringIO(text))
            if r["iso3"] in codes and r["period"] == "estimate"]
    write_path = wpp_file
    with open(write_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["iso3", "year", "fertility_rate"], lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(keep, key=lambda r: (r["iso3"], int(r["year"]))))
wpp = {(r["iso3"], int(r["year"])): float(r["fertility_rate"]) for r in csv.DictReader(open(wpp_file))}

rows, by_country = [], defaultdict(list)
for r in sorted(cohort, key=lambda r: (r["entity"], int(r["year"]))):
    by, ccf = int(r["year"]), float(r["ccf__birth_order_total"])
    code = r["code"] if r["code"] and not r["code"].startswith("OWID_") else ""
    tfr = wpp.get((code, by + 30)) if code else None
    rows.append(dict(country=r["entity"], iso3=code, birth_year=by, completed_fertility=ccf,
                     year_at_30=by + 30, period_fertility_at_30=round(tfr, 3) if tfr is not None else "",
                     difference=round(ccf - tfr, 3) if tfr is not None else ""))
    by_country[r["entity"]].append(rows[-1])
write("cohort-fertility.csv", list(rows[0]), rows)

countries = []
for name, rs in sorted(by_country.items()):
    years = [r["birth_year"] for r in rs]
    assert years == list(range(years[0], years[-1] + 1)), f"gap in cohorts: {name}"
    low = min(rs, key=lambda r: r["completed_fertility"])
    countries.append(dict(country=name, iso3=rs[0]["iso3"], first_cohort=years[0], last_cohort=years[-1],
                          first_completed_fertility=rs[0]["completed_fertility"], last_completed_fertility=rs[-1]["completed_fertility"],
                          lowest_completed_fertility=low["completed_fertility"], lowest_cohort=low["birth_year"]))
write("countries.csv", list(countries[0]), countries)

lookup = {(r["iso3"], r["birth_year"]): r["completed_fertility"] for r in rows if r["iso3"]}
last = max(y for (_, y) in lookup)
chart = [dict(birth_year=y, **{short: lookup.get((c, y), "") for c, short in CHART}) for y in range(CHART_FROM, last + 1)]
write("selected-countries.csv", ["birth_year"] + [s for _, s in CHART], chart)

# Checks
assert len(rows) == len(cohort)
assert all(0.5 < r["completed_fertility"] < 5 for r in rows)
assert len({(r["country"], r["birth_year"]) for r in rows}) == len(rows)
print(f"ok: {len(rows)} cohort rows, {len(countries)} countries, {sum(1 for r in rows if r['difference'] != '')} with UN period rate")
