import pandas as pd
import random
import os

BASE_DIR = os.path.dirname(__file__)

products = pd.read_csv(os.path.join(BASE_DIR, "products.csv"))

bundles = [
    ["T-Shirt", "Jeans", "Sneakers"],
    ["Shirt", "Jeans", "Sneakers"],
    ["Hoodie", "Jeans", "Sneakers"],
    ["Dress", "Heels", "Handbag"],
    ["Top", "Skirt", "Handbag"],
    ["Kurti", "Handbag"],
    ["Running Shoes", "Cap", "Backpack"],
    ["Watch", "Wallet", "Belt"],
    ["Jacket", "Jeans", "Boots"],
    ["Travel Bag", "Cap", "Sunglasses"]
]

transactions = []

transaction_id = 1

for _ in range(1000):

    bundle = random.choice(bundles)

    for item in bundle:

        matched = products[products["Subcategory"] == item]

        if len(matched) > 0:
            product = matched.sample(1).iloc[0]

            transactions.append([
                transaction_id,
                product["Product_Name"]
            ])

    transaction_id += 1

df = pd.DataFrame(
    transactions,
    columns=["Transaction_ID", "Product_Name"]
)

df.to_csv(
    os.path.join(BASE_DIR, "transactions.csv"),
    index=False
)

print("Transactions Generated Successfully!")