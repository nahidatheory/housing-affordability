"""Download Numbeo's property tables for 2015-2026 and save the places this project studies.

Run:  python fetch_data.py
Writes data/countries.csv and data/us_cities.csv, one row per place per year.
"""
import html
import json
import re
import time
from pathlib import Path

import pandas as pd
import requests

YEARS = range(2015, 2027)
COUNTRIES = [
    # Gulf (GCC)
    "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Bahrain", "Oman",
    # Europe
    "United Kingdom", "Germany", "France", "Spain", "Italy", "Netherlands",
]
STATES = {
    "CA": "California", "NY": "New York", "TX": "Texas", "FL": "Florida", "OH": "Ohio",
    "IL": "Illinois", "WA": "Washington", "MA": "Massachusetts", "GA": "Georgia", "AZ": "Arizona",
}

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


def year_data(year):
    countries = table(f"https://www.numbeo.com/property-investment/rankings_by_country.jsp?title={year}")
    countries = countries[countries.place.isin(COUNTRIES)].assign(year=year)

    cities = table(f"https://www.numbeo.com/property-investment/rankings.jsp?title={year}")
    pattern = r", (" + "|".join(STATES) + r"), United States$"
    cities = cities[cities.place.str.contains(pattern.replace("(", "(?:", 1))].copy()
    cities["state"] = cities.place.str.extract(pattern)[0].map(STATES)
    cities["city"] = cities.place.str.split(",").str[0]
    return countries, cities.drop(columns="place").assign(year=year)


def main():
    Path("data").mkdir(exist_ok=True)
    countries, cities = [], []
    for year in YEARS:
        c, t = year_data(year)
        countries.append(c)
        cities.append(t)
        print(f"{year}: {len(c)} countries, {len(t)} US cities")
        time.sleep(1)  # be polite to Numbeo
    pd.concat(countries).to_csv("data/countries.csv", index=False)
    pd.concat(cities).to_csv("data/us_cities.csv", index=False)
    write_derived_data()


METRICS = ["price_to_income", "mortgage_pct_income", "price_to_rent_centre", "price_to_rent_outside"]


def core_cities(cities):
    """A state's core cities: those Numbeo lists in at least 10 of the 12 years."""
    listed = cities.groupby(["state", "city"]).year.nunique()
    return listed[listed >= cities.year.nunique() - 2].reset_index()[["state", "city"]]


def state_averages(cities):
    """Average each state's core cities, only in years when all of them are listed.

    Averaging whatever cities happen to be listed makes a state jump when Numbeo adds or
    drops a small city (California is 20 cities in 2022 and 2 in 2024), and New York City
    sometimes appears again as Brooklyn or Queens. A fixed set of cities avoids both.
    """
    core = core_cities(cities)
    c = cities.merge(core, on=["state", "city"])
    g = c.groupby(["state", "year"])
    states = g[METRICS].mean().round(1)
    states["cities"] = g.city.apply(lambda s: ", ".join(sorted(s)))
    complete = g.size().values == core.groupby("state").size().loc[states.index.get_level_values("state")].values
    return states[complete].reset_index()


def write_derived_data():
    """Write data/us_states.csv and docs/data.js (the web app's data) from the two downloaded tables."""
    countries = pd.read_csv("data/countries.csv")
    cities = pd.read_csv("data/us_cities.csv")
    state_averages(cities).to_csv("data/us_states.csv", index=False)
    states = pd.read_csv("data/us_states.csv").rename(columns={"state": "place"})
    cities = cities.merge(core_cities(cities), on=["state", "city"])

    def series(df, key):
        out = {}
        for r in df.itertuples():
            rent = (r.price_to_rent_centre + r.price_to_rent_outside) / 2
            out.setdefault(getattr(r, key), {})[str(r.year)] = [
                round(r.price_to_income, 1), round(r.mortgage_pct_income, 1), round(rent, 1)]
        return out

    gulf = COUNTRIES[:6]
    places = [{"n": n, "g": "Gulf" if n in gulf else "Europe", "d": d}
              for n, d in series(countries, "place").items()]
    core = cities.groupby("state").city.unique()
    places += [{"n": n, "g": "US state", "core": sorted(core[n]), "d": d}
               for n, d in series(states, "place").items()]
    city_state = dict(zip(cities.city + cities.state, cities.state))
    cities["key"] = cities.city + cities.state
    city_list = [{"n": k[: -len(city_state[k])], "s": city_state[k], "d": d}
                 for k, d in series(cities, "key").items()]

    data = {"years": list(YEARS), "places": places, "cities": city_list}
    Path("docs").mkdir(exist_ok=True)
    Path("docs/data.js").write_text("// Generated by fetch_data.py from data/*.csv\nwindow.HOUSING = "
                                    + json.dumps(data, separators=(",", ":")) + ";\n")


if __name__ == "__main__":
    main()
