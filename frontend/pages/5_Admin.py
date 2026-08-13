import streamlit as st
import pandas as pd
from pathlib import Path
from components import navbar

# 1. Page Config
st.set_page_config(
    page_title="VELORA | Admin Management",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Render Navbar
navbar.navbar()

# 3. Path Setup & Data Loading
# Since the app runs from 'frontend', we go up ONE level to reach 'velora', then into 'data'
BASE_DIR = Path(__file__).resolve().parent.parent.parent # or use the absolute path below if needed
DATA_PATH = Path(r"C:\Users\Samegha\OneDrive\Desktop\velora\data\products.csv")
IMG_DIR = Path(r"C:\Users\Samegha\OneDrive\Desktop\velora\assets\products")
IMG_DIR.mkdir(parents=True, exist_ok=True)

def load_data():
    if DATA_PATH.exists():
        df = pd.read_csv(DATA_PATH)
        for col in ["Product_ID", "Product_Name", "Category", "Brand", "Price", "Rating", "Description", "Image"]:
            if col not in df.columns:
                df[col] = ""
        return df
    else:
        st.error(f"Looking for CSV here: {DATA_PATH}")
        return pd.DataFrame(columns=["Product_ID", "Product_Name", "Category", "Brand", "Price", "Rating", "Description", "Image"])

def save_data(df):
    df.to_csv(DATA_PATH, index=False)

df_products = load_data()
# 4. Custom Styling (Velora Theme)
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    .admin-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 32px;
        font-weight: 700;
        color: #1A1A1A;
        margin-bottom: 5px;
    }
    .admin-subtitle {
        color: #8C7B6B;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 25px;
        font-weight: 600;
    }
    .metric-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 20px;
        border: 1px solid #E2DACF;
        text-align: center;
    }
    .metric-num {
        font-size: 28px;
        font-weight: 700;
        color: #1A1A1A;
        font-family: 'Playfair Display', Georgia, serif;
    }
    .metric-label {
        font-size: 11px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        font-weight: 600;
    }
    [data-testid="stImage"] img {
        border-radius: 8px;
        object-fit: cover !important;
        height: 80px !important;
    }
</style>
""", unsafe_allow_html=True)

# 5. Header & Overview Metrics
st.markdown("<h1 class='admin-title'>ADMIN DASHBOARD</h1>", unsafe_allow_html=True)
st.markdown("<div class='admin-subtitle'>Product Management & Inventory Control</div>", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)
with m1:
    st.markdown(f"<div class='metric-card'><div class='metric-num'>{len(df_products)}</div><div class='metric-label'>Total Products</div></div>", unsafe_allow_html=True)
with m2:
    categories_cnt = df_products["Category"].nunique() if not df_products.empty else 0
    st.markdown(f"<div class='metric-card'><div class='metric-num'>{categories_cnt}</div><div class='metric-label'>Categories</div></div>", unsafe_allow_html=True)
with m3:
    brands_cnt = df_products["Brand"].nunique() if not df_products.empty else 0
    st.markdown(f"<div class='metric-card'><div class='metric-num'>{brands_cnt}</div><div class='metric-label'>Active Brands</div></div>", unsafe_allow_html=True)
with m4:
    avg_price = f"₹{df_products['Price'].astype(float).mean():.0f}" if not df_products.empty and "Price" in df_products.columns else "₹0"
    st.markdown(f"<div class='metric-card'><div class='metric-num'>{avg_price}</div><div class='metric-label'>Avg Price</div></div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 6. CRUD Navigation Tabs
tab_view, tab_add, tab_edit, tab_delete = st.tabs([
    "📋 Inventory View (Read)", 
    "➕ Add Product (Create)", 
    "✏️ Edit Product (Update)", 
    "🗑️ Delete Product"
])

# --- TAB 1: READ (INVENTORY VIEW) ---
with tab_view:
    st.subheader("Current Catalog")
    
    if df_products.empty:
        st.info("No products found in database.")
    else:
        # Search & Filter bar
        c_search, c_cat = st.columns([3, 1])
        with c_search:
            search_query = st.text_input("🔍 Search Catalog", placeholder="Search by name, brand, or ID...", label_visibility="collapsed")
        with c_cat:
            cats = ["All Categories"] + list(df_products["Category"].dropna().unique())
            selected_cat = st.selectbox("Category Filter", options=cats, label_visibility="collapsed")
        
        filtered_df = df_products.copy()
        if search_query:
            filtered_df = filtered_df[
                filtered_df["Product_Name"].astype(str).str.contains(search_query, case=False) |
                filtered_df["Brand"].astype(str).str.contains(search_query, case=False) |
                filtered_df["Product_ID"].astype(str).str.contains(search_query, case=False)
            ]
        if selected_cat != "All Categories":
            filtered_df = filtered_df[filtered_df["Category"] == selected_cat]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            column_config={
                "Price": st.column_config.NumberColumn(format="₹%.2f"),
                "Rating": st.column_config.NumberColumn(format="⭐ %.1f")
            },
            hide_index=True
        )

# --- TAB 2: CREATE (ADD PRODUCT) ---
with tab_add:
    st.subheader("Add New Product")
    
    with st.form("add_product_form", clear_on_submit=True):
        col_left, col_right = st.columns(2)
        
        with col_left:
            new_id = st.text_input("Product ID", value=f"P{len(df_products)+101}", help="Unique identifier e.g., P101")
            new_name = st.text_input("Product Name", placeholder="e.g., Silk Slip Dress")
            new_brand = st.text_input("Brand", value="VELORA")
            new_category = st.text_input("Category", placeholder="e.g., Apparel, Accessories")
            
        with col_right:
            new_price = st.number_input("Price (₹)", min_value=0.0, value=1499.0, step=100.0)
            new_rating = st.slider("Rating", min_value=1.0, max_value=5.0, value=4.5, step=0.1)
            uploaded_file = st.file_uploader("Product Image", type=["png", "jpg", "jpeg", "webp"])
        
        new_desc = st.text_area("Description", placeholder="Enter detailed product description...")
        
        submitted = st.form_submit_button("✨ Add Product to Store", type="primary", use_container_width=True)
        
        if submitted:
            if not new_name or not new_id:
                st.error("Please fill in required fields (Product ID and Product Name).")
            elif new_id in df_products["Product_ID"].astype(str).values:
                st.error(f"Product ID '{new_id}' already exists. Please use a unique ID.")
            else:
                img_filename = "default.jpg"
                if uploaded_file is not None:
                    img_filename = f"{new_id}_{uploaded_file.name}"
                    save_path = IMG_DIR / img_filename
                    with open(save_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())

                new_row = {
                    "Product_ID": new_id,
                    "Product_Name": new_name,
                    "Category": new_category,
                    "Brand": new_brand,
                    "Price": new_price,
                    "Rating": new_rating,
                    "Description": new_desc,
                    "Image": img_filename
                }
                
                df_products = pd.concat([df_products, pd.DataFrame([new_row])], ignore_index=True)
                save_data(df_products)
                st.success(f"Successfully added **{new_name}**!")
                st.rerun()

# --- TAB 3: UPDATE (EDIT PRODUCT) ---
with tab_edit:
    st.subheader("Edit Product Details")
    
    if df_products.empty:
        st.info("No products to edit.")
    else:
        prod_to_edit = st.selectbox(
            "Select Product to Edit",
            options=df_products["Product_ID"].tolist(),
            format_func=lambda x: f"{x} - {df_products[df_products['Product_ID'] == x]['Product_Name'].values[0]}"
        )
        
        selected_row = df_products[df_products["Product_ID"] == prod_to_edit].iloc[0]
        
        with st.form("edit_product_form"):
            col_e1, col_e2 = st.columns(2)
            
            with col_e1:
                edit_name = st.text_input("Product Name", value=str(selected_row.get("Product_Name", "")))
                edit_brand = st.text_input("Brand", value=str(selected_row.get("Brand", "")))
                edit_category = st.text_input("Category", value=str(selected_row.get("Category", "")))
                
            with col_e2:
                edit_price = st.number_input("Price (₹)", min_value=0.0, value=float(selected_row.get("Price", 0)))
                edit_rating = st.slider("Rating", min_value=1.0, max_value=5.0, value=float(selected_row.get("Rating", 5.0)), step=0.1)
                new_image_file = st.file_uploader("Replace Image (Optional)", type=["png", "jpg", "jpeg", "webp"])

            edit_desc = st.text_area("Description", value=str(selected_row.get("Description", "")))
            
            update_btn = st.form_submit_button("Update Product Details", type="primary", use_container_width=True)
            
            if update_btn:
                img_filename = selected_row.get("Image", "")
                if new_image_file is not None:
                    img_filename = f"{prod_to_edit}_{new_image_file.name}"
                    save_path = IMG_DIR / img_filename
                    with open(save_path, "wb") as f:
                        f.write(new_image_file.getbuffer())

                df_products.loc[df_products["Product_ID"] == prod_to_edit, [
                    "Product_Name", "Category", "Brand", "Price", "Rating", "Description", "Image"
                ]] = [edit_name, edit_category, edit_brand, edit_price, edit_rating, edit_desc, img_filename]
                
                save_data(df_products)
                st.success(f"Product **{prod_to_edit}** updated successfully!")
                st.rerun()

# --- TAB 4: DELETE PRODUCT ---
with tab_delete:
    st.subheader("Remove Product from Catalog")
    
    if df_products.empty:
        st.info("Catalog is empty.")
    else:
        prod_to_del = st.selectbox(
            "Select Product to Delete",
            options=df_products["Product_ID"].tolist(),
            format_func=lambda x: f"{x} - {df_products[df_products['Product_ID'] == x]['Product_Name'].values[0]}"
        )
        
        target_row = df_products[df_products["Product_ID"] == prod_to_del].iloc[0]
        
        st.warning(f"⚠️ Are you sure you want to delete **{target_row['Product_Name']}** (ID: {prod_to_del})?")
        
        col_del1, col_del2 = st.columns([1, 4])
        with col_del1:
            if st.button("🔴 Confirm Delete", type="primary", use_container_width=True):
                df_products = df_products[df_products["Product_ID"] != prod_to_del]
                save_data(df_products)
                st.success("Product permanently deleted.")
                st.rerun()