---
files:
  - path: olist_customers_dataset.csv
    rows: 99441
  - path: olist_geolocation_by_zip_prefix.csv
    rows: 19015
  - path: olist_order_items_dataset.csv
    rows: 112650
  - path: olist_order_payments_dataset.csv
    rows: 103886
  - path: olist_order_reviews_dataset.csv
    rows: 99224
  - path: olist_orders_dataset.csv
    rows: 99441
  - path: olist_products_dataset.csv
    rows: 32951
  - path: olist_sellers_dataset.csv
    rows: 3095
  - path: product_category_name_translation.csv
    rows: 71
---
# Olist Brazilian E-Commerce (anchor company for lectures)

About 100k orders placed on the Olist marketplace in Brazil, 2016–2018, in linked tables:
orders, order items, payments, reviews, customers, sellers, products, geolocation.

- **Source:** Olist, "Brazilian E-Commerce Public Dataset by Olist", Kaggle:
  https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **License:** CC BY-NC-SA 4.0. Redistributed here unmodified for non-commercial teaching,
  except the geolocation table (see below).
- **Change:** `olist_geolocation_dataset.csv` (about 1M rows) was reduced to one row per
  zip-code prefix (median latitude/longitude): `olist_geolocation_by_zip_prefix.csv`.
