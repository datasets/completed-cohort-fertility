Women born in the early 1970s in Spain, Italy and Japan had 1.40 to 1.45 children each over their lives, down from 2.1 to 2.6 for women born in 1940; in the United States they had 2.2. This dataset gives completed cohort fertility, the number of children women actually had by the end of their reproductive lives, by year of birth, for 36 countries and areas from the Human Fertility Database. Alongside each cohort is the UN's yearly (period) fertility rate in the year those women turned 30, as a reference point.

## What stands out

- **Lifetime fertility is below 2.1 in most countries covered.** Of the 28 countries and areas with figures for women born in 1970 or later, 25 are below the replacement level of about 2.1 children per woman for their latest cohort. Only Iceland (2.26), the United States (2.22) and Ireland (2.10) reach it.
- **The lowest are in southern Europe and East Asia.** Women born in 1973 in Spain had 1.40 children on average, in Italy 1.45, and those born in 1974 in Japan 1.44 and in Taiwan 1.59.
- **Completed fertility ended up above the yearly rate at 30.** For women born from 1960 to 1975, completed fertility exceeded the UN period rate in the year they turned 30 in 373 of 385 comparisons, by about a quarter of a child on average. Demographers attribute part of such gaps to women having children later, which lowers yearly rates while the delay lasts ([Bongaarts and Feeney 1998](https://knowledgecommons.popcouncil.org/departments_sbsr-pgy/248/)); this comparison alone does not measure that effect.
- **Completed fertility also fell between these cohorts:** in Japan from 2.06 for women born in 1940 to 1.44 for those born in 1974, in Italy from 2.19 to 1.45.

## Data

- `data/cohort-fertility.csv`: one row per country and birth year (1,337 rows): completed fertility; the year the cohort turned 30; the UN period fertility rate that year; and the difference.
- `data/countries.csv`: one row per country (36 rows): first and last cohort, with the first, last and lowest completed fertility.
- `data/selected-countries.csv`: completed fertility for the six countries in the chart (United States, France, Sweden, Japan, Italy, Spain), by birth year from 1930.

Cohorts run from as early as 1876 (Sweden) to 1975 at the latest, since a cohort's fertility is complete only once women reach their late 40s. Coverage differs by country: see `countries.csv`.

## Caveats

- **The latest cohorts are women born in the early 1970s.** Completed fertility says nothing yet about women born in the 1980s and 1990s.
- **The two measures come from different sources.** Completed fertility is the Human Fertility Database's estimate; the period rate is the UN's World Population Prospects 2024 estimate. The period rate at 30 is a simple reference point: period rates combine women of different ages and cohorts, and are not a forecast of any cohort's eventual fertility.
- East and West Germany, England and Wales, Scotland and Northern Ireland are reported separately and have no UN period rate here; the UK and its constituent areas overlap. France is metropolitan France only. UN period rates start in 1950, so cohorts born before 1920 have none.

## Source and licence

Human Fertility Database (2026), completed cohort fertility, as republished with minor processing by [Our World in Data](https://ourworldindata.org/grapher/cohort-fertility-rate) and retrieved on 13 December 2026. HFD: Human Fertility Database, Max Planck Institute for Demographic Research (Germany) and Vienna Institute of Demography (Austria), [www.humanfertility.org](https://www.humanfertility.org/). UN period fertility rates from United Nations, Department of Economic and Social Affairs, Population Division (2024), World Population Prospects 2024, via [core/world-population-prospects](https://datahub.io/core/world-population-prospects).

Licence: the HFD's estimates are published under [CC BY 4.0](https://www.humanfertility.org/Data/UserAgreement); the UN figures under CC BY 3.0 IGO. Credit both.

## Upkeep

Frozen snapshot, retrieved on 13 December 2026. `scripts/build.py` rebuilds the tables from the archived files; pass the UN CSV (a path or `https://datahub.io/core/world-population-prospects/_r/-/data/population-indicators.csv`) as its argument to refresh the UN subset.
