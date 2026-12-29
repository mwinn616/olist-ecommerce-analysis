import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

#Load CSV data into pandas
orders = pd.read_csv('data/olist_orders_dataset.csv')
items = pd.read_csv('data/olist_order_items_dataset.csv')
reviews = pd.read_csv('data/olist_order_reviews_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')
payments = pd.read_csv('data/olist_order_payments_dataset.csv')

#Create SQLite connection
conn = sqlite3.connect('olist.db')

#Load each dataframe into SQLite as a table
orders.to_sql('orders', conn, if_exists='replace', index=False)
items.to_sql('items', conn, if_exists='replace', index=False)
reviews.to_sql('reviews', conn, if_exists='replace', index=False)
products.to_sql('products', conn, if_exists='replace', index=False)
payments.to_sql('payments', conn, if_exists='replace', index=False)


print("Data loaded into SQLite database successfully.")

cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())

query = """
SELECT
    p.product_category_name,
    ROUND(SUM(i.price), 2) AS total_revenue,
    COUNT(i.order_id) AS total_orders
FROM items i
JOIN products p ON i.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 10;
"""

top_categories = pd.read_sql_query(query, conn)
print(top_categories)

translations = {
    'beleza_saude': 'Health & Beauty',
    'relogios_presentes': 'Watches & Gifts',
    'cama_mesa_banho': 'Bed, Bath & Table',
    'esporte_lazer': 'Sports & Leisure',
    'informatica_acessorios': 'Computer Accessories',
    'moveis_decoracao': 'Furniture & Decor',
    'cool_stuff': 'Cool Stuff',
    'utilidades_domesticas': 'Home Appliances',
    'automotivo': 'Automotive',
    'ferramentas_jardim': 'Tools & Garden'
}

top_categories['category_en'] = top_categories['product_category_name'].map(translations)

plt.figure(figsize=(10, 6))
plt.barh(top_categories['category_en'][::-1], top_categories['total_revenue'][::-1], color='steelblue')
plt.xlabel('Total Revenue (BRL)')
plt.title('Top 10 Product Categories by Revenue')
plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'R${x/1e6:.1f}M'))
plt.tight_layout()
plt.savefig('charts/top_categories.png')
plt.show()
print("Chart saved")

# merge orders and reviews on order_id
delivery_reviews = orders.merge(reviews[['order_id', 'review_score']], on='order_id')

# convert timestamp columns to datetime
delivery_reviews['order_purchase_timestamp'] = pd.to_datetime(delivery_reviews['order_purchase_timestamp'])
delivery_reviews['order_delivered_customer_date'] = pd.to_datetime(delivery_reviews['order_delivered_customer_date'])

# drop rows where delivery date is missing
delivery_reviews = delivery_reviews.dropna(subset=['order_delivered_customer_date'])

# calculate delivery days
delivery_reviews['delivery_days'] = (
    delivery_reviews['order_delivered_customer_date'] - 
    delivery_reviews['order_purchase_timestamp']
).dt.days

# group by review score and get average delivery days
delivery_summary = delivery_reviews.groupby('review_score')['delivery_days'].mean().round(1).reset_index()
delivery_summary.columns = ['review_score', 'avg_delivery_days']

print(delivery_summary)

plt.figure(figsize=(8, 5))
plt.bar(delivery_summary['review_score'], delivery_summary['avg_delivery_days'], color='steelblue')
plt.xlabel('Review Score (1-5)')
plt.ylabel('Average Delivery Days')
plt.title('Delivery Time vs Customer Review Score')
plt.xticks([1, 2, 3, 4, 5])
for i, row in delivery_summary.iterrows():
    plt.text(row['review_score'], row['avg_delivery_days'] + 0.3, str(row['avg_delivery_days']), ha='center', fontsize=10)
plt.tight_layout()
plt.savefig('charts/delivery_vs_reviews.png')
plt.show()
print("Chart saved")

# ensure datetime format
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'])

# extract year-month
orders['order_month'] = orders['order_purchase_timestamp'].dt.to_period('M')

# count orders per month
monthly_orders = orders.groupby('order_month')['order_id'].count().reset_index()
monthly_orders.columns = ['month', 'order_count']

print(monthly_orders)

monthly_orders = monthly_orders[:-2]

plt.figure(figsize=(12, 5))
plt.plot(monthly_orders['month'].astype(str), monthly_orders['order_count'], marker='o', color='steelblue')
plt.xticks(rotation=45, ha='right')
plt.xlabel('Month')
plt.ylabel('Number of Orders')
plt.title('Monthly Order Volume (2016-2018)')
plt.tight_layout()
plt.savefig('charts/monthly_orders.png')
plt.show()
print("Chart saved")
