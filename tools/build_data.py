"""Build course/data/ from original sources. Run once; re-run to refresh.

Kaggle datasets (need a login) are read from ~/Documents/teaching/downloads/.
Everything else is downloaded from its public source.
Case-challenge base data goes to ~/Documents/teaching/private/data/ (never published).
"""
import io
import zipfile
from pathlib import Path
from urllib.request import Request, urlopen

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]          # ~/Documents/teaching
DATA = ROOT / "course" / "data"
PRIVATE = ROOT / "private" / "data"
DOWNLOADS = ROOT / "downloads"


def fetch(url: str) -> bytes:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (course-data-builder)"})
    with urlopen(req, timeout=300) as r:
        return r.read()


def save(df: pd.DataFrame, folder: Path, name: str, gz: bool = False) -> tuple[str, int]:
    folder.mkdir(parents=True, exist_ok=True)
    fname = f"{name}.csv.gz" if gz else f"{name}.csv"
    df.to_csv(folder / fname, index=False)
    return fname, len(df)


def readme(folder: Path, files: list[tuple[str, int]], body: str) -> None:
    fm = "---\nfiles:\n" + "".join(f"  - path: {f}\n    rows: {n}\n" for f, n in files) + "---\n"
    (folder / "README.md").write_text(fm + body.strip() + "\n")


def olist():
    out = DATA / "olist"
    z = zipfile.ZipFile(DOWNLOADS / "olist.zip")
    files = []
    for n in sorted(z.namelist()):
        df = pd.read_csv(z.open(n))
        stem = n.removesuffix(".csv")
        if stem == "olist_geolocation_dataset":
            # One row per zip-code prefix (median coordinates) instead of ~1M rows.
            df = (df.groupby("geolocation_zip_code_prefix", as_index=False)
                    .agg(geolocation_lat=("geolocation_lat", "median"),
                         geolocation_lng=("geolocation_lng", "median"),
                         geolocation_city=("geolocation_city", "first"),
                         geolocation_state=("geolocation_state", "first")))
            stem = "olist_geolocation_by_zip_prefix"
        files.append(save(df, out, stem))
    readme(out, files, """
# Olist Brazilian E-Commerce (anchor company for lectures)

About 100k orders placed on the Olist marketplace in Brazil, 2016–2018, in linked tables:
orders, order items, payments, reviews, customers, sellers, products, geolocation.

- **Source:** Olist, "Brazilian E-Commerce Public Dataset by Olist", Kaggle:
  https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **License:** CC BY-NC-SA 4.0. Redistributed here unmodified for non-commercial teaching,
  except the geolocation table (see below).
- **Change:** `olist_geolocation_dataset.csv` (about 1M rows) was reduced to one row per
  zip-code prefix (median latitude/longitude): `olist_geolocation_by_zip_prefix.csv`.
""")


def ibm_hr():
    z = zipfile.ZipFile(DOWNLOADS / "ibm_hr.zip")
    df = pd.read_csv(z.open(z.namelist()[0]))
    out = PRIVATE / "ibm_hr_attrition"
    readme(out, [save(df, out, "ibm_hr_attrition")], """
# IBM HR Analytics Employee Attrition (Case Challenge 2 base; private until release)
- **Source:** https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
  (fictional data created by IBM data scientists)
- **License:** Open Database License (ODbL) as listed on Kaggle.
""")


def online_retail_ii():
    raw = fetch("https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip")
    z = zipfile.ZipFile(io.BytesIO(raw))
    xlsx = [n for n in z.namelist() if n.endswith(".xlsx")][0]
    df = pd.read_excel(z.open(xlsx), sheet_name="Year 2010-2011")
    out = DATA / "online_retail_ii"
    readme(out, [save(df, out, "online_retail_2010_2011", gz=True)], """
# Online Retail II (Lab 1)
Transactions of a UK-based online gift retailer, Dec 2010 – Dec 2011 (the "Year 2010-2011" sheet).
Deliberately messy: cancellations, negative quantities, missing customer IDs.
- **Source:** Chen, D. (2012). Online Retail II. UCI Machine Learning Repository.
  https://doi.org/10.24432/C5CG6D
- **License:** CC BY 4.0
""")


def online_news():
    z = zipfile.ZipFile(io.BytesIO(fetch(
        "https://archive.ics.uci.edu/static/public/332/online+news+popularity.zip")))
    name = [n for n in z.namelist() if n.endswith("OnlineNewsPopularity.csv")][0]
    df = pd.read_csv(z.open(name), skipinitialspace=True)
    df.columns = df.columns.str.strip()
    out = DATA / "online_news"
    readme(out, [save(df, out, "online_news_popularity", gz=True)], """
# Online News Popularity (Lab 3)
About 40k Mashable articles (2013–2015) with 58 features; target `shares`.
- **Source:** Fernandes, K., Vinagre, P., Cortez, P., & Sernadela, P. (2015). Online News Popularity.
  UCI Machine Learning Repository. https://doi.org/10.24432/C5NS3V
- **License:** CC BY 4.0
""")


def bank_marketing():
    outer = zipfile.ZipFile(io.BytesIO(fetch(
        "https://archive.ics.uci.edu/static/public/222/bank+marketing.zip")))
    inner = zipfile.ZipFile(io.BytesIO(outer.read("bank-additional.zip")))
    name = [n for n in inner.namelist() if n.endswith("bank-additional-full.csv")][0]
    df = pd.read_csv(inner.open(name), sep=";")
    out = DATA / "bank_marketing"
    readme(out, [save(df, out, "bank_additional_full", gz=True)], """
# Bank Marketing (Lab 4)
Direct telemarketing campaigns of a Portuguese bank, May 2008 – Nov 2010; target `y`
(did the client subscribe to a term deposit). Note: `duration` is only known after the call ends.
- **Source:** Moro, S., Rita, P., & Cortez, P. (2014). Bank Marketing. UCI Machine Learning Repository.
  https://doi.org/10.24432/C5K306
- **License:** CC BY 4.0
""")


def credit_default():
    z = zipfile.ZipFile(io.BytesIO(fetch(
        "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip")))
    name = [n for n in z.namelist() if n.endswith(".xls")][0]
    df = pd.read_excel(z.open(name), header=1)
    out = DATA / "credit_default_tw"
    readme(out, [save(df, out, "credit_card_default", gz=True)], """
# Default of Credit Card Clients, Taiwan (Lab 6)
30,000 credit card clients, April – September 2005; target `default payment next month`.
- **Source:** Yeh, I.-C. (2009). Default of Credit Card Clients. UCI Machine Learning Repository.
  https://doi.org/10.24432/C55S3H
- **License:** CC BY 4.0
""")


def hotel_bookings():
    df = pd.read_csv(io.BytesIO(fetch(
        "https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv")))
    out = DATA / "hotel_bookings"
    readme(out, [save(df, out, "hotel_bookings", gz=True)], """
# Hotel Booking Demand (Lab 5)
Bookings at a city hotel and a resort hotel in Portugal, July 2015 – August 2017; target `is_canceled`.
Note: `reservation_status` reveals the outcome (leakage).
- **Source:** Antonio, N., de Almeida, A., & Nunes, L. (2019). Hotel booking demand datasets.
  *Data in Brief*, 22, 41–49. https://doi.org/10.1016/j.dib.2018.11.126
  (copy from TidyTuesday 2020-02-11)
- **License:** CC BY 4.0
""")


def telco_churn():
    df = pd.read_csv(io.BytesIO(fetch(
        "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv")))
    out = DATA / "telco_churn"
    readme(out, [save(df, out, "telco_customer_churn")], """
# IBM Telco Customer Churn (Lab 7)
7,043 customers of a fictional telecom company; target `Churn`.
- **Source:** IBM sample data, https://github.com/IBM/telco-customer-churn-on-icp4d
- **License:** Apache 2.0 (repository license)
""")


AIRBNB_SNAPSHOT = "2026-09-14"


def airbnb_nyc():
    url = (f"https://data.insideairbnb.com/united-states/ny/new-york-city/"
           f"{AIRBNB_SNAPSHOT}/data/listings.csv.gz")
    df = pd.read_csv(io.BytesIO(fetch(url)), compression="gzip", low_memory=False)
    keep = ["id", "host_id", "host_since", "host_is_superhost", "host_listings_count",
            "neighbourhood_cleansed", "neighbourhood_group_cleansed", "latitude", "longitude",
            "property_type", "room_type", "accommodates", "bathrooms", "bedrooms", "beds",
            "amenities", "price", "minimum_nights", "availability_365", "number_of_reviews",
            "review_scores_rating", "review_scores_location", "reviews_per_month",
            "instant_bookable", "last_review"]
    df = df[[c for c in keep if c in df.columns]]
    out = DATA / "airbnb_nyc"
    readme(out, [save(df, out, f"listings_{AIRBNB_SNAPSHOT}", gz=True)], f"""
# Inside Airbnb: New York City listings (Lab 2)
Snapshot of {AIRBNB_SNAPSHOT}; a subset of columns. Target for the lab: nightly `price`
(a string like "$150.00" that students must clean).
- **Source:** Inside Airbnb, http://insideairbnb.com/get-the-data/
- **License:** CC BY 4.0
""")


if __name__ == "__main__":
    for step in [olist, ibm_hr, online_retail_ii, online_news, bank_marketing,
                 credit_default, hotel_bookings, telco_churn, airbnb_nyc]:
        print(f"building {step.__name__} ...", flush=True)
        step()
    print("done")
