# Housing affordability: Gulf vs Europe vs US states (2025)

How many years of income does it take to buy a home, and how much of a paycheck does the mortgage eat?
This project compares **10 places**: the UAE, Saudi Arabia, the UK, Germany, France, and the US states of California, New York, Texas, Florida and Ohio.

![Price-to-income ratio](charts/price_to_income.png)

## Findings

1. **Europe is the least affordable group.** France needs 10.3 years of household income to buy a home, Germany 8.9 and the UK 8.8. A mortgage takes 65–74% of household income.
2. **The Gulf splits in two.** The UAE (7.0 years) sits closer to Europe. Saudi Arabia (3.1 years) is one of the cheapest places here, with a mortgage of only 24% of income.
3. **US states range widely.** New York (8.7) is as hard as the UK, but only because of New York City (14.2); Buffalo is 3.2. Texas (3.2) and Ohio (2.8) are the most affordable US states here.
4. **Renting vs buying.** In Europe a home costs 21–32 years of rent, so renting is relatively cheap. In Texas and Ohio it's under 10 years, so buying pays off faster.

![Mortgage as share of income](charts/mortgage_share.png)
![Price-to-rent ratio](charts/price_to_rent.png)

## Data and method

- **Source:** [Numbeo Property Prices Index 2025](https://www.numbeo.com/property-investment/rankings_by_country.jsp?title=2025), country and [city](https://www.numbeo.com/property-investment/rankings.jsp?title=2025) tables.
- **Price-to-income:** price of a 90 m² apartment ÷ yearly household net income (1.5 × average net salary).
- **US states:** Numbeo reports cities, so each state is the simple average of its listed cities (2–6 per state).

## Limits

- Numbeo is crowd-sourced and weighted toward big cities, so it describes urban housing rather than whole countries.
- State figures are unweighted city averages.
- One year only, so it shows levels, not trends.

## Run it

```bash
pip install -r requirements.txt
python fetch_data.py        # refresh data/ from Numbeo
jupyter notebook analysis.ipynb
```

## Files

| File | What it is |
|---|---|
| `fetch_data.py` | Downloads the Numbeo tables and saves the 10 places to `data/` |
| `data/countries.csv` | The 5 countries |
| `data/us_cities.csv` | The 18 US cities used for the 5 states |
| `analysis.ipynb` | State averages, charts and findings |
| `charts/` | Chart images used in this README |
