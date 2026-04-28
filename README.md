# Olist E-Commerce Analysis

Analyzed 100k+ real e-commerce orders from Olist, a Brazilian marketplace, to surface insights on revenue, customer satisfaction, and growth trends.

## Key Findings

- Health & Beauty was the top revenue category at $1.26M, followed by Watches & Gifts at $1.2M
- Delivery time is strongly correlated with customer satisfaction — 1-star reviews averaged 20.8 days to deliver vs 10.2 days for 5-star reviews
- Order volume grew 20x from early 2017 to late 2018, with a notable spike in November 2017 consistent with Black Friday demand

## Tools
Python, pandas, SQLite, matplotlib

## How to Run
Download the Olist dataset from Kaggle, place CSVs in `/data`, then run:
```python3 analysis.py```

## Charts
![Top Categories](charts/top_categories.png)
![Delivery vs Reviews](charts/delivery_vs_reviews.png)
![Monthly Orders](charts/monthly_orders.png)
```