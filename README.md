# Olist E-Commerce Analysis

Analyzed about 99,000 real orders from Olist, a Brazilian online marketplace, to look at revenue, customer satisfaction and growth.

## Key Findings

- Health & Beauty was the top revenue category at R$1.26M, followed by Watches & Gifts at R$1.21M (item prices, excluding shipping)
- Slower deliveries went with lower ratings: 1-star orders took 20.8 days to arrive on average, vs 10.2 days for 5-star orders
- Monthly orders grew about 8x, from 800 in January 2017 to 6,512 in August 2018, with a one-day peak of 1,176 orders on Black Friday (November 24, 2017)

## Tools
Python, pandas, SQLite, matplotlib

## How to Run
Download the Olist dataset from Kaggle, place CSVs in `/data`, then run:
```python3 analysis.py```

## Charts
![Top Categories](charts/top_categories.png)
![Delivery vs Reviews](charts/delivery_vs_reviews.png)
![Monthly Orders](charts/monthly_orders.png)
