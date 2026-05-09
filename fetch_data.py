"""Download Numbeo's 2025 property tables and save the places this project studies.

Run:  python fetch_data.py
Writes data/countries.csv and data/us_cities.csv.
"""
import html
import re
from pathlib import Path

import pandas as pd
import requests

YEAR = 2025
COUNTRIES = ["United Arab Emirates", "Saudi Arabia", "United Kingdom", "Germany", "France"]
STATES = {"CA": "California", "NY": "New York", "TX": "Texas", "FL": "Florida", "OH": "Ohio"}

COLUMNS = [
    "rank", "place", "price_to_income", "rental_yield_centre", "rental_yield_outside",
    "price_to_rent_centre", "price_to_rent_outside", "mortgage_pct_income", "affordability_index",
]


def table(url):
    page = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30).text
    rows = []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
        cells = [html.unescape(re.sub("<[^>]+>", "", td)).strip()
                 for td in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(cells) == len(COLUMNS):
            rows.append(cells)
    df = pd.DataFrame(rows, columns=COLUMNS).drop(columns="rank")
    num = df.columns.drop("place")
    df[num] = df[num].apply(pd.to_numeric, errors="coerce")
    return df


def main():
    Path("data").mkdir(exist_ok=True)

    countries = table(f"https://www.numbeo.com/property-investment/rankings_by_country.jsp?title={YEAR}")
    countries = countries[countries.place.isin(COUNTRIES)]
    countries.to_csv("data/countries.csv", index=False)

    cities = table(f"https://www.numbeo.com/property-investment/rankings.jsp?title={YEAR}")
    pattern = r", (" + "|".join(STATES) + r"), United States$"
    cities = cities[cities.place.str.contains(pattern.replace("(", "(?:", 1))].copy()
    cities["state"] = cities.place.str.extract(pattern)[0].map(STATES)
    cities["city"] = cities.place.str.split(",").str[0]
    cities.drop(columns="place").to_csv("data/us_cities.csv", index=False)

    print(f"{len(countries)} countries, {len(cities)} US cities saved")


if __name__ == "__main__":
    main()
