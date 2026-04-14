import pandas as pd
import random

stocks = ["Apple", "Tesla", "Google", "Amazon", "Microsoft"]

price_range = {
    "Apple": (140, 180),
    "Tesla": (650, 800),
    "Google": (2400, 2800),
    "Amazon": (3000, 3600),
    "Microsoft": (250, 320)
}

data = []

for _ in range(500):
    stock = random.choice(stocks)
    t_type = random.choice(["buy", "sell"])
    quantity = random.randint(1, 20)
    price = round(random.uniform(*price_range[stock]), 2)

    data.append([stock, t_type, quantity, price])

df = pd.DataFrame(data, columns=["item", "type", "quantity", "price"])

df.to_csv("transactions_large.csv", index=False)

print("✅ Dataset generated: transactions_large.csv")