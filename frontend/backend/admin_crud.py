import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSV_PATH = ROOT / "data" / "products.csv"


def load_products():
    return pd.read_csv(CSV_PATH)


def save_products(df):
    df.to_csv(CSV_PATH, index=False)


def add_product(product):

    df = load_products()

    new_id = df["Product_ID"].max() + 1

    product["Product_ID"] = new_id

    df = pd.concat(
        [df, pd.DataFrame([product])],
        ignore_index=True
    )

    save_products(df)