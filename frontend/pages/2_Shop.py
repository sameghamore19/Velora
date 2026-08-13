import streamlit as st
import pandas as pd
from pathlib import Path
from components import navbar
# Place this in your shop.py or header layout section
if st.button("❤️ Go to Wishlist"):
    st.switch_page("pages/9_Wishlist.py")
# 1. Page Config (Wide Layout)
st.set_page_config(
    page_title="VELORA | Shop Collection",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Shared Navbar
navbar.navbar()

# 3. Custom Styling
# 3. Custom Styling (Fixed Navbar Overlap & Text Visibility)
st.markdown("""
<style>
    /* 1. Add extra top padding so navigation buttons are fully visible */
    .stApp {
        background-color: #FAF8F5;
    }

    .main .block-container {
        padding-top: 4.5rem !important;  /* Prevents navbar from cutting off top text */
        padding-bottom: 3rem !important;
        max-width: 95% !important;
    }

    /* 2. Fix Search Input & Select Box styling */
    div[data-baseweb="input"], div[data-baseweb="select"] {
        border-radius: 8px !important;
        border: 1px solid #E2DACF !important;
        background-color: #FFFFFF !important;
    }

    /* 3. Product Cards Typography */
    .product-brand {
        font-size: 11px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        font-weight: 600;
        margin-top: 8px;
        margin-bottom: 2px;
    }

    .product-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 16px;
        font-weight: 600;
        color: #1A1A1A;
        margin-bottom: 6px;
        line-height: 1.2;
        /* Allow title to wrap or stay clean */
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .product-price {
        font-size: 15px;
        font-weight: 600;
        color: #8C7B6B;
    }

    .rating-badge {
        display: inline-block;
        background-color: #F4EFEA;
        color: #555555;
        padding: 2px 7px;
        border-radius: 4px;
        font-size: 12px;
        font-weight: 500;
        float: right;
    }

    /* 4. Fix Product Image Height */
    [data-testid="stImage"] img {
        height: 260px !important;
        object-fit: cover !important;
        border-radius: 10px;
        transition: transform 0.3s ease;
    }

    [data-testid="stImage"]:hover img {
        transform: scale(1.02);
    }
</style>
""", unsafe_allow_html=True)

# 4. Folder paths
# 4. Folder paths
# Hardcoded absolute path to match your local Windows workspace perfectly
ROOT = Path(r"C:\Users\Samegha\OneDrive\Desktop\velora")

# Assets are inside frontend
prod_dir = ROOT / "frontend" / "assets" / "products"

# CSV is inside velora/data
csv_path = ROOT / "data" / "products.csv"

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

if csv_path.exists():
    df = load_data(csv_path)
else:
    st.error(f"Could not find `products.csv` file at `{csv_path}`.")
    st.stop()
    
# 5. Header & Search Controls
st.markdown('<h1 style="font-family:\'Playfair Display\', serif; letter-spacing: 3px; text-align:center; margin-bottom: 25px;">DISCOVER THE COLLECTION</h1>', unsafe_allow_html=True)

col_search, col_cat = st.columns([3, 1])

with col_search:
    search_query = st.text_input("🔍 Search Product", placeholder="Search by name or brand...", label_visibility="collapsed")

# Get category list dynamically from CSV
categories = ["All Categories"] + sorted(df["category"].dropna().unique().tolist()) if "category" in df.columns else ["All Categories"]

with col_cat:
    selected_category = st.selectbox("Category", categories, label_visibility="collapsed")

# 6. Filter DataFrame
filtered_df = df.copy()

if search_query:
    filtered_df = filtered_df[
        filtered_df["name"].astype(str).str.contains(search_query, case=False, na=False) |
        filtered_df["brand"].astype(str).str.contains(search_query, case=False, na=False)
    ]

if selected_category != "All Categories" and "category" in filtered_df.columns:
    filtered_df = filtered_df[filtered_df["category"] == selected_category]

st.markdown(f"<p style='color: #777; margin: 20px 0;'>Showing <b>{len(filtered_df)}</b> products</p>", unsafe_allow_html=True)

# 7. Render Product Grid (4 Columns)
# Default fallback image if local file is missing or empty
DEFAULT_IMG = "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=500"

# 7. Render Product Grid (4 Columns per row)
# Default fallback image if local file is missing or empty
DEFAULT_IMG = "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=500"

# 7. Render Product Grid (4 Columns per row)

products = filtered_df.reset_index(drop=True)

for i in range(0, len(products), 4):

    cols = st.columns(4)

    for col, (_, row) in zip(cols, products.iloc[i:i+4].iterrows()):

        with col:

            # Extract filename
            raw_img_name = row.get("Image", "")
            img_filename = str(raw_img_name).strip() if pd.notna(raw_img_name) else ""

            local_img_path = prod_dir / img_filename

            if img_filename and local_img_path.exists():
                img_to_show = str(local_img_path)
            else:
                img_to_show = DEFAULT_IMG

            # Display image
            st.image(img_to_show, width="stretch")

            # Product Details
            brand = row.get("Brand", "Velora")
            name = row.get("Product_Name", "Product")
            price = f"₹{row.get('Price', 0)}"
            rating = row.get("Rating", "5.0")
            prod_id = row.get("Product_ID", i)

            st.markdown(
                f'<div class="product-brand">{brand}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="product-title">{name}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<span class="product-price">{price}</span> '
                f'<span class="rating-badge">⭐ {rating}</span>',
                unsafe_allow_html=True
            )

           # Change from 2 columns to 3 columns to fit View, Cart, and Wishlist neatly
            btn1, btn2, btn3 = st.columns(3)

            with btn1:
                if st.button("View", key=f"view_{prod_id}", use_container_width=True):
                    st.session_state["selected_product_id"] = prod_id
                    st.session_state["selected_product_name"] = name
                    st.switch_page("pages/6_Product.py")

            with btn2:
                if st.button("Cart", key=f"cart_{prod_id}", use_container_width=True):
                    if "cart" not in st.session_state:
                        st.session_state["cart"] = []

                    existing = next(
                        (item for item in st.session_state["cart"] if item["id"] == prod_id),
                        None
                    )

                    if existing:
                        existing["qty"] += 1
                    else:
                        st.session_state["cart"].append({
                            "id": prod_id,
                            "name": name,
                            "brand": brand,
                            "price": float(row.get("Price", 0)),
                            "image": img_to_show,
                            "qty": 1
                        })
                    st.toast(f"Added {name} to cart 🛍️")

            with btn3:
                # Check if item is already in wishlist to toggle icon/state
                if "wishlist" not in st.session_state:
                    st.session_state["wishlist"] = []

                is_in_wishlist = any(item["id"] == prod_id for item in st.session_state["wishlist"])
                wish_label = "❤️" if is_in_wishlist else "🤍"

                if st.button(wish_label, key=f"wish_{prod_id}", use_container_width=True):
                    if is_in_wishlist:
                        st.session_state["wishlist"] = [item for item in st.session_state["wishlist"] if item["id"] != prod_id]
                        st.toast(f"Removed {name} from Wishlist")
                    else:
                        st.session_state["wishlist"].append({
                            "id": prod_id,
                            "name": name,
                            "brand": brand,
                            "price": float(row.get("Price", 0)),
                            "image": img_to_show
                        })
                        st.toast(f"Added {name} to Wishlist ❤️")
                    st.rerun()