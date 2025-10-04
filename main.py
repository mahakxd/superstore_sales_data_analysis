import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import os

df = pd.read_csv(r"D:\superstore_sales\Sample - Superstore.csv", encoding='ISO-8859-1')
print("Loaded:", df.shape)

df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
df.drop_duplicates(inplace=True)
df.dropna(subset=['Sales', 'Profit', 'Quantity', 'Discount'], inplace=True)

df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month
df['Profit Margin'] = df['Profit'] / df['Sales']

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_margin = df['Profit Margin'].mean()
cust = df['Customer ID'].nunique()
orders = df['Order ID'].nunique()

print("\nKPIs:")
print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Avg Profit Margin: {avg_margin:.2%}")
print(f"Customers: {cust}")
print(f"Orders: {orders}")

ans = input("Download charts? (Y/N): ").strip().upper()
path = "charts"
if ans == "Y" and not os.path.exists(path):
    os.makedirs(path)

sales_time = df.groupby('Order Date')['Sales'].sum().reset_index()
plt.figure(figsize=(12,6))
sns.lineplot(x='Order Date', y='Sales', data=sales_time)
plt.title('Sales Over Time')
plt.xticks(rotation=45)
plt.tight_layout()
if ans == "Y":
    plt.savefig(f"{path}/sales_time.png")
plt.show()

top_p = df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6))
sns.barplot(x=top_p.values, y=top_p.index, color='Steelblue')
plt.title('Top 10 Products by Profit')
plt.tight_layout()
if ans == "Y":
    plt.savefig(f"{path}/top_products.png")
plt.show()

region_sales = df.groupby('Region')['Sales'].sum().reset_index()
fig = px.bar(region_sales, x='Region', y='Sales', title='Sales by Region', text='Sales')
if ans == "Y":
    fig.write_image(f"{path}/sales_region.png")
fig.show()

plt.figure(figsize=(10,6))
sns.scatterplot(x='Discount', y='Profit', data=df, hue='Category', s=80)
plt.title('Profit vs Discount')
plt.tight_layout()
if ans == "Y":
    plt.savefig(f"{path}/profit_discount.png")
plt.show()

if ans == "Y":
    print(f"Saved in: {path}")
else:
    print("Displayed only.")

X = df[['Sales', 'Quantity', 'Discount']]
y = df['Profit']
xtr, xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(xtr, ytr)
yp = model.predict(xte)
r2 = r2_score(yte, yp)
print(f"\nR²: {r2:.2f}")

df['Predicted Profit'] = model.predict(X)

top_pred = df.groupby('Product Name')['Predicted Profit'].sum().sort_values(ascending=False).head(5)
low_pred = df.groupby('Product Name')['Predicted Profit'].sum().sort_values().head(5)
top_reg = df.groupby('Region')['Profit'].sum().sort_values(ascending=False).head(3)
low_reg = df.groupby('Region')['Profit'].sum().sort_values().head(3)

print("\nTop 5 Products Predicted Profit:")
print(top_pred)
print("\nBottom 5:")
print(low_pred)
print("\nTop 3 Regions:")
print(top_reg)
print("\nBottom 3:")
print(low_reg)

df.to_excel("Superstore_cleaned_with_predictions.xlsx", index=False)
print("\nExported 'Superstore_cleaned_with_predictions.xlsx'")
