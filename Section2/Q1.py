import pandas as pd

df = pd.read_csv("./product.csv")
df["date"] = pd.to_datetime(df["date"])

meanPrice = df["price"].mean()
totalSales = df["price"].sum()
salesByDate = df.groupby("date")["price"].sum()
maxSalesDay = salesByDate.idxmax()
maxSalesAmount = salesByDate.max()

print(f"Average price: {meanPrice:.0f}")
print(f"Total sales: {totalSales:.0f}")
print(f"Highest sales in a single day: {maxSalesAmount:.0f} on {maxSalesDay.date()}")
