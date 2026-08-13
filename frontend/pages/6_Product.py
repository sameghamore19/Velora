import streamlit as st
import pandas as pd
from pathlib import Path
from components import navbar
from backend.recommendation import get_recommendations

# 1. Page Config
st.set_page_config(
    page_title="VELORA | Product Details",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Navbar
navbar.navbar()

# 3. Custom Styling
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    .main .block-container {
        padding-top: 4.5rem !important;
        padding-bottom: 3rem !important;
        max-width: 90% !important;
    }
    .product-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 32px;
        font-weight: 700;
        color: #1A1A1A;
        margin-bottom: 10px;
    }
    .product-price {
        font-size: 24px;
        font-weight: 600;
        color: #8C7B6B;
        margin-bottom: 15px;
    }
    .rec-card-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 15px;
        font-weight: 600;
        color: #1A1A1A;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }
    .rec-card-brand {
        font-size: 11px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
    }
    [data-testid="stImage"] img {
        border-radius: 10px;
        object-fit: cover !important;
    }
</style>
""", unsafe_allow_html=True)

# 4. Paths & Data Loading
ROOT = Path(__file__).resolve().parents[2]

# CSV location
csv_path = ROOT / "data" / "products.csv"

# Product images location
prod_dir = ROOT / "frontend" / "assets" / "products"

DEFAULT_IMG = "https://images.unsplash.com/photo-1523381210434-271e8be1f52b?w=500"

if csv_path.exists():
    df = pd.read_csv(csv_path)
else:
    st.error("Products file not found.")
    st.stop()

# 5. Get Selected Product ID from Session
selected_id = st.session_state.get("selected_product_id", 1)
product_row = df[df["Product_ID"] == selected_id]

if product_row.empty:
    product_row = df.iloc[[0]]

item = product_row.iloc[0]

# --- MAIN PRODUCT DISPLAY ---
st.markdown("<br>", unsafe_allow_html=True)
col_img, col_info = st.columns([1, 1], gap="large")

with col_img:
    img_name = str(item.get("Image", "")).strip()
    img_path = prod_dir / img_name
    img_show = str(img_path) if img_name and img_path.exists() else DEFAULT_IMG
    st.image(img_show, use_container_width=True)

with col_info:
    st.markdown(f"<span style='color:#8C7B6B; text-transform:uppercase; letter-spacing:2px; font-weight:600;'>{item.get('Brand', 'VELORA')}</span>", unsafe_allow_html=True)
    st.markdown(f"<h1 class='product-title'>{item.get('Product_Name', 'Product')}</h1>", unsafe_allow_html=True)
    st.markdown(f"<div class='product-price'>₹{item.get('Price', 0)} <span style='font-size:16px; color:#555;'>⭐ {item.get('Rating', '5.0')}</span></div>", unsafe_allow_html=True)
    
    st.write(item.get("Description", "Premium quality item curated by Velora."))
    st.markdown("<br>", unsafe_allow_html=True)
    
    # --- ACTION BUTTONS (CART & WISHLIST) ---
    col_p1, col_p2 = st.columns(2)

    with col_p1:
        if st.button("🛒 Add to Cart", type="primary", use_container_width=True):
            if "cart" not in st.session_state:
                st.session_state["cart"] = []
            
            existing = next((i for i in st.session_state["cart"] if i["id"] == item.get("Product_ID")), None)
            if existing:
                existing["qty"] += 1
            else:
                st.session_state["cart"].append({
                    "id": item.get("Product_ID"),
                    "name": item.get("Product_Name"),
                    "brand": item.get("Brand", "VELORA"),
                    "price": float(item.get("Price", 0)),
                    "image": img_show,
                    "qty": 1
                })
            st.toast(f"Added **{item.get('Product_Name')}** to cart!", icon="🛒")

    with col_p2:
        if st.button("❤️ Add to Wishlist", use_container_width=True):
            if "wishlist" not in st.session_state:
                st.session_state["wishlist"] = []
            
            prod_id = item.get("Product_ID")
            prod_name = item.get("Product_Name")
            
            existing_wish = next((w for w in st.session_state["wishlist"] if w["id"] == prod_id), None)
            
            if not existing_wish:
                st.session_state["wishlist"].append({
                    "id": prod_id,
                    "name": prod_name,
                    "brand": item.get("Brand", "VELORA"),
                    "price": float(item.get("Price", 0)),
                    "image": img_show
                })
                st.toast(f"Added **{prod_name}** to your wishlist!", icon="❤️")
            else:
                st.toast(f"**{prod_name}** is already in your wishlist.", icon="ℹ️")

# --- RECOMMENDATION SECTION ---
st.markdown("<h2 style='font-family: \"Playfair Display\", serif;'>YOU MIGHT ALSO LIKE</h2>", unsafe_allow_html=True)
st.caption("Recommended products curated using Market Basket Analysis & AI matching")

# Call recommendation logic
rec_df = get_recommendations(item.get("Product_Name"), df, top_n=4)

rec_cols = st.columns(4)

for idx, (_, rec_row) in enumerate(rec_df.iterrows()):
    with rec_cols[idx % 4]:
        r_img_name = str(rec_row.get("Image", "")).strip()
        r_img_path = prod_dir / r_img_name
        r_img_show = str(r_img_path) if r_img_name and r_img_path.exists() else DEFAULT_IMG
        
        st.image(r_img_show, use_container_width=True)
        st.markdown(f"<div class='rec-card-brand'>{rec_row.get('Brand')}</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='rec-card-title'>{rec_row.get('Product_Name')}</div>", unsafe_allow_html=True)
        st.write(f"₹{rec_row.get('Price')} | ⭐ {rec_row.get('Rating')}")
        
        if st.button("View Product", key=f"rec_btn_{rec_row.get('Product_ID')}_{idx}", use_container_width=True):
            st.session_state["selected_product_id"] = rec_row.get("Product_ID")
            st.rerun()