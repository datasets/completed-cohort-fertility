# Fact check: completed-cohort-fertility

Claims to check: README lede, "What stands out", Data counts, Caveats, the `description`, and the view (title and labels).

Rebuild: `python3 scripts/build.py` (uses the archived UN subset; must leave `data/` unchanged). Recompute every number from `data/*.csv` and check a few rows against `archive/owid-cohort-fertility-rate.csv` and the live OWID CSV (https://ourworldindata.org/grapher/cohort-fertility-rate.csv), and UN values against https://datahub.io/core/world-population-prospects.

Claims not in the data: HFD licence (CC BY 4.0, archived user agreement page); replacement level about 2.1; that postponement depresses period rates (the tempo effect, Bongaarts and Feeney 1998).
