import pandas as pd
import random
import os

# Categories and Products
products = {
    "Men": ["T-Shirt", "Shirt", "Jeans", "Hoodie", "Jacket"],
    "Women": ["Dress", "Top", "Jeans", "Skirt", "Kurti"],
    "Footwear": ["Sneakers", "Running Shoes", "Boots", "Sandals", "Heels"],
    "Accessories": ["Watch", "Cap", "Wallet", "Belt", "Sunglasses"],
    "Bags": ["Backpack", "Handbag", "Travel Bag", "Laptop Bag", "Sling Bag"]
}

brands = [
    "Nike", "Adidas", "Puma", "Levi's", "Zara",
    "H&M", "Allen Solly", "Louis Philippe",
    "Van Heusen", "Roadster", "ONLY", "Biba"
]

rows = []

product_id = 1

for i in range(500):

    category = random.choice(list(products.keys()))
    subcategory = random.choice(products[category])
    brand = random.choice(brands)

    product_name = f"{brand} {subcategory}"

    original_price = random.randint(30, 300)
    discount = random.choice([10, 15, 20, 25, 30, 40])

    price = round(original_price * (1 - discount / 100), 2)

    rating = round(random.uniform(3.8, 5.0), 1)

    stock = random.randint(10, 100)

    description = f"Premium {subcategory} by {brand}"

    image = f"{subcategory.lower().replace(' ', '_')}.jpg"

    rows.append([
        product_id,
        product_name,
        category,
        subcategory,
        brand,
        price,
        original_price,
        discount,
        rating,
        stock,
        description,
        image
    ])

    product_id += 1

df = pd.DataFrame(
    rows,
    columns=[
        "Product_ID",
        "Product_Name",
        "Category",
        "Subcategory",
        "Brand",
        "Price",
        "Original_Price",
        "Discount",
        "Rating",
        "Stock",
        "Description",
        "Image"
    ]
)

# ✅ Always save inside the data folder
output_path = os.path.join(os.path.dirname(__file__), "products.csv")
df.to_csv(output_path, index=False)

print("✅ 500 Fashion Products Generated Successfully!")