import pandas as pd
from pathlib import Path

print("ADMIN_UTILS FILE:", __file__)

ROOT = Path(__file__).resolve().parents[2]
print("ROOT =", ROOT)

CSV_PATH = ROOT / "data" / "products.csv"
print("CSV_PATH =", CSV_PATH)

CSV_PATH = ROOT / "data" / "products.csv"

print("CSV PATH =", CSV_PATH)

def load_products():
    return pd.read_csv(CSV_PATH)


def save_products(df):
    df.to_csv(CSV_PATH, index=False)


def add_product(product):

    df = load_products()

    new_id = int(df["Product_ID"].max()) + 1

    product["Product_ID"] = new_id

    df = pd.concat(
        [df, pd.DataFrame([product])],
        ignore_index=True
    )

    save_products(df)


def update_product(product_id, updated_product):

    df = load_products()

    idx = df[df["Product_ID"] == product_id].index[0]

    updated_product["Product_ID"] = product_id

    df.loc[idx] = updated_product

    save_products(df)


def delete_product(product_id):

    df = load_products()

    df = df[df["Product_ID"] != product_id]

    save_products(df)