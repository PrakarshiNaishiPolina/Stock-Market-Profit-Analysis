import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("transactions_large.csv")

df["total"] = df["quantity"] * df["price"]

buy_df = df[df["type"] == "buy"]
sell_df = df[df["type"] == "sell"]

total_profit = sell_df["total"].sum() - buy_df["total"].sum()
print("💰 Total Profit/Loss:", total_profit)

profit_per_stock = (
    sell_df.groupby("item")["total"].sum()
    - buy_df.groupby("item")["total"].sum()
)

print("\n📈 Profit per Stock:")
print(profit_per_stock)

shares = df.groupby(["item", "type"])["quantity"].sum().unstack()
shares["remaining"] = shares["buy"] - shares["sell"]

print("\n📦 Remaining Shares:")
print(shares["remaining"])

best_stock = profit_per_stock.idxmax()
worst_stock = profit_per_stock.idxmin()

print("\n🏆 Best Stock:", best_stock)
print("📉 Worst Stock:", worst_stock)

# Profit per Stock Bar Chart
plt.figure()
profit_per_stock.plot(kind="bar")
plt.title("Profit per Stock")
plt.xlabel("Stock")
plt.ylabel("Profit")
plt.show()

# Buy vs Sell Comparison
buy_total = buy_df.groupby("item")["total"].sum()
sell_total = sell_df.groupby("item")["total"].sum()

comparison = pd.DataFrame({
    "Buy": buy_total,
    "Sell": sell_total
})

plt.figure()
comparison.plot(kind="bar")
plt.title("Buy vs Sell Comparison")
plt.xlabel("Stock")
plt.ylabel("Amount")
plt.show()

#  Remaining Shares Pie Chart
plt.figure()

shares_positive = shares["remaining"][shares["remaining"] > 0]

print("\n⚠️ Stocks with negative holdings:")
print(shares[shares["remaining"] < 0])


shares_positive = shares["remaining"][shares["remaining"] > 0]

print("\n⚠️ Stocks with negative holdings:")
print(shares[shares["remaining"] < 0])

plt.figure()
shares_positive.plot(kind="pie", autopct="%1.1f%%")
plt.title("Portfolio Distribution (Remaining Shares)")
plt.ylabel("")
plt.show()