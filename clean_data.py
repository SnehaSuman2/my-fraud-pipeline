import pandas as pd

# Load raw data
df = pd.read_csv("data/raw.csv")

# Remove rows where amount is negative
df = df[df["amount"] >= 0]

# Save cleaned data
df.to_csv("data/clean.csv", index=False)

print("Clean data created successfully!")