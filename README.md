# Housing affordability: Gulf vs Europe vs US states (2015–2026)

How many years of income does it take to buy a home, how much of a paycheck does the mortgage eat, and how has that changed since 2015?
This project compares **22 places**: six Gulf countries (UAE, Saudi Arabia, Qatar, Kuwait, Bahrain, Oman), six European countries (UK, Germany, France, Spain, Italy, Netherlands) and ten US states (California, New York, Texas, Florida, Ohio, Illinois, Washington, Massachusetts, Georgia, Arizona).

**Try the interactive app: https://nahidatheory.github.io/housing-affordability/** (or open `docs/index.html` locally). Press play to watch the ranking change from 2015 to 2026, switch between years of income, mortgage share and years of rent, and click a place to see its history.

![Price-to-income ratio](charts/price_to_income.png)

## Findings (2026)

1. **New York City is the hardest place here to buy a home:** 13.5 years of income, with a mortgage of 120% of household income.
2. **Europe comes next, but the gap has narrowed.** All six European countries need 7.5–8.6 years of income, and a mortgage takes 54–66% of household income. France peaked at 13.5 years in 2021 and is now 8.6.
3. **The UAE is the big mover.** It went from 3.0 years in 2023 to 7.4 in 2026, now the least affordable Gulf country and level with the Netherlands. Saudi Arabia sat near 2.8 for a decade and has risen to 4.3. Oman (3.8) is now the cheapest Gulf country here.
4. **The rest of the US ranges widely.** California (7.6, the average of Los Angeles, San Diego, San Francisco and San Jose) and Massachusetts (Boston, 7.4) are as hard as Europe. Illinois (Chicago, 2.9), Georgia (Atlanta, 3.1) and Ohio (Columbus, 3.3) are the most affordable of all 22 places.
5. **Since 2015**, Germany and the Netherlands (+1.3 years each), the UAE and Saudi Arabia (+1.2) got harder; Italy got easier (−3.4).
6. **Renting vs buying.** In Europe a home costs 18–28 years of rent, so renting is relatively cheap. In seven of the ten US states it is under 13 years, so buying pays off faster. California, Massachusetts and New York City (14–17 years) are the exceptions.

![Price-to-income over time, countries](charts/trend_countries.png)
![Price-to-income over time, US cities](charts/trend_us_cities.png)
![Mortgage as share of income](charts/mortgage_share.png)
![Price-to-rent ratio](charts/price_to_rent.png)

## Data and method

- **Source:** Numbeo Property Prices Index, 2015–2026, [country](https://www.numbeo.com/property-investment/rankings_by_country.jsp) and [city](https://www.numbeo.com/property-investment/rankings.jsp) tables (one page per year).
- **Price-to-income:** price of a 90 m² apartment ÷ yearly household net income (1.5 × average net salary).
- **US states:** Numbeo reports cities, and the cities it lists change a lot from year to year. Each state is the average of its core cities (those listed in at least 10 of the 12 years), counted only in years when all of them are listed. See `data/us_states.csv`.
- **Trends:** shown for countries and for the 20 US cities listed in at least 10 of the 12 years. A dashed line joins the years either side of a gap.

## Limits

- Numbeo is crowd-sourced and weighted toward big cities, so it describes urban housing rather than whole countries.
- Small samples make some years jumpy (New York City 21.6 in 2016, Kuwait 11.8 in 2017). Read trends over several years, not one-year moves.
- A place is missing in years when too few people submitted prices; 2024 has only 6 US cities.
- A state is the plain average of its core cities (1 to 4 per state), so it describes those cities, not the whole state. New York State here is New York City only, because Buffalo is listed in just 8 of the 12 years.

## Run it

```bash
pip install -r requirements.txt
python fetch_data.py        # refresh data/ from Numbeo (12 pages each for countries and cities)
jupyter notebook analysis.ipynb
open docs/index.html        # the interactive app
```

## Files

| File | What it is |
|---|---|
| `fetch_data.py` | Downloads the Numbeo tables for 2015–2026, saves the 22 places to `data/`, builds the state averages and writes `docs/data.js` for the app |
| `docs/index.html` | The interactive app: one page, no build step |
| `docs/data.js` | The app's data, generated from `data/*.csv` |
| `data/countries.csv` | The 12 countries, one row per country per year |
| `data/us_cities.csv` | US cities in the 10 states, one row per city per year |
| `data/us_states.csv` | State averages built from each state's core cities |
| `analysis.ipynb` | State averages, charts, trends and findings; saves the charts to `charts/` |
| `charts/` | Chart images used in this README |
