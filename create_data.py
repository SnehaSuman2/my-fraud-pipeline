import pandas as pd
import random
import os

# create data folder if not exists
os.makedirs("data", exist_ok=True)

data = []

for i in range(2000):
    amount = random.uniform(-100, 5000)  # some negative values
    is_fraud = 1 if random.random() < 0.05 else 0  # 5% fraud
    data.append([i, amount, is_fraud])

df = pd.DataFrame(data, columns=["transaction_id", "amount", "is_fraud"])

df.to_csv("data/raw.csv", index=False)

print("Raw data created!")