# Provenance

Retrieved 2026-12-13.

| File here | Source | Notes |
|---|---|---|
| `owid-cohort-fertility-rate.csv` | https://ourworldindata.org/grapher/cohort-fertility-rate.csv?v=1&csvType=full&useColumnShortNames=true | Our World in Data's republication of the Human Fertility Database's completed cohort fertility (column `ccf__birth_order_total`): entity, code, birth year, value. Byte for byte. |
| `owid-cohort-fertility-rate.metadata.json` | same, `.metadata.json` | OWID's citation: "Human Fertility Database (2026) – with minor processing by Our World in Data." |
| `hfd-user-agreement.html` | https://www.humanfertility.org/Data/UserAgreement | The HFD licence statement: "The HFD data is licensed under a Creative Commons Attribution 4.0 International License ... The data constructed by the HFD are published under the CC BY 4.0 license." (Input data from national providers stay under their own terms; completed cohort fertility is an HFD estimate.) |
| `wpp-fertility-rate.csv` | DataHub core/world-population-prospects, `data/population-indicators.csv` | UN WPP 2024 total fertility rate, estimates only, for the countries in the HFD series (iso3, year, fertility_rate). |

## What the build does

`scripts/build.py` keeps the HFD values unchanged, adds the UN period rate for the year each cohort turned 30 (matched on ISO3; OWID's `OWID_` codes and the UK nations without a code get none), and writes the country summary and the six-country chart table. Checks: one row per country and birth year; no gaps in any country's run of cohorts; values between 0.5 and 5.

## Licence

HFD estimates: CC BY 4.0 (credit the Human Fertility Database, Max Planck Institute for Demographic Research and Vienna Institute of Demography). UN WPP 2024: CC BY 3.0 IGO.
