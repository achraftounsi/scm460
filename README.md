# SCM 460 – Business Intelligence and Analytics

Binghamton University, School of Management · Spring 2027 · Mon/Wed 11:45 AM – 1:15 PM
Instructor: Dr. Ash Tounsi

Course notebooks and datasets. Grades, submissions, and announcements are on **Brightspace**.

## How to use this repo
Open any notebook in Google Colab from the links posted on Brightspace. Nothing to install: each notebook loads its data from this repo.

## Readings (free)
- James, Witten, Hastie, Tibshirani & Taylor, *An Introduction to Statistical Learning with Applications in Python* (2023): https://www.statlearning.com
- McKinney, *Python for Data Analysis*, 3rd ed.: https://wesmckinney.com/book

## Layout
- `data/`: datasets, each with a README giving source, license, and citation
- `sessions/`: lecture demos and lab notebooks, one folder per session
- `async_week/`: Week 2 self-paced module (Jan 25–29)
- `case_challenges/`, `project/`: briefs and rubrics, posted when released

## Datasets
| Folder | Used in | Rows | Source |
|---|---|---|---|
| `olist/` | Lectures (anchor company) | 99,441 orders, 9 tables | Olist via Kaggle, CC BY-NC-SA 4.0 |
| `online_retail_ii/` | Lab 1 | 541,910 | UCI, CC BY 4.0 |
| `airbnb_nyc/` | Lab 2 | 29,918 | Inside Airbnb (Sep 14, 2026 snapshot), CC BY 4.0 |
| `online_news/` | Lab 3 | 39,644 | UCI, CC BY 4.0 |
| `bank_marketing/` | Lab 4 | 41,188 | UCI, CC BY 4.0 |
| `hotel_bookings/` | Lab 5 | 119,390 | Antonio et al. (2019), CC BY 4.0 |
| `credit_default_tw/` | Lab 6 | 30,000 | UCI, CC BY 4.0 |
| `telco_churn/` | Lab 7 | 7,043 | IBM sample data |

Each folder's README has the full citation. Load in Colab with, e.g.:
```python
import pandas as pd
BASE = "https://raw.githubusercontent.com/achraftounsi/scm460/main/data"
orders = pd.read_csv(f"{BASE}/olist/olist_orders_dataset.csv")
```
