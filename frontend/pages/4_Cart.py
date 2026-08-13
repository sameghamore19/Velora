import streamlit as st
import pandas as pd
from pathlib import Path
from components import navbar

# 1. Page Config
st.set_page_config(
    page_title="VELORA | Shopping Cart",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Navbar
navbar.navbar()

# 3. Ensure Session State Cart Exists
if "cart" not in st.session_state:
    st.session_state["cart"] = []

# 4. Custom Styling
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
    .cart-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 30px;
        font-weight: 700;
        color: #1A1A1A;
        margin-bottom: 20px;
    }
    .cart-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 15px;
        border: 1px solid #E2DACF;
    }
    .summary-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 25px;
        border: 1px solid #E2DACF;
    }
    .item-brand {
        font-size: 11px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        font-weight: 600;
    }
    .item-name {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 18px;
        font-weight: 600;
        color: #1A1A1A;
    }
    .item-price {
        font-size: 16px;
        font-weight: 600;
        color: #8C7B6B;
    }
    [data-testid="stImage"] img {
        border-radius: 8px;
        object-fit: cover !important;
        height: 100px !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='cart-title'>YOUR SHOPPING CART</h1>", unsafe_allow_html=True)

# 5. Check Cart Items
if len(st.session_state["cart"]) == 0:
    st.info("Your cart is currently empty.")
    if st.button("Continue Shopping", type="primary"):
        st.switch_page("pages/2_Shop.py")
else:
    col_items, col_summary = st.columns([2, 1], gap="large")

    with col_items:
        for idx, item in enumerate(st.session_state["cart"]):
            st.markdown("<div class='cart-card'>", unsafe_allow_html=True)
            c_img, c_details, c_qty, c_action = st.columns([1, 2, 1, 1])
            
            with c_img:
                st.image(item["image"], use_container_width=True)
            
            with c_details:
                st.markdown(f"<div class='item-brand'>{item['brand']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='item-name'>{item['name']}</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='item-price'>₹{item['price']}</div>", unsafe_allow_html=True)
            
            with c_qty:
                st.write("**Qty**")
                new_qty = st.number_input(
                    "Qty", 
                    min_value=1, 
                    value=int(item["qty"]), 
                    key=f"qty_{item['id']}_{idx}", 
                    label_visibility="collapsed"
                )
                st.session_state["cart"][idx]["qty"] = new_qty
            
            with c_action:
                st.write("")
                st.write("")
                if st.button("❌ Remove", key=f"del_{item['id']}_{idx}"):
                    st.session_state["cart"].pop(idx)
                    st.rerun()
            
            st.markdown("</div>", unsafe_allow_html=True)

    with col_summary:
        st.markdown("<div class='summary-card'>", unsafe_allow_html=True)
        st.subheader("Order Summary")
        st.markdown("---")
        
        subtotal = sum(float(i["price"]) * int(i["qty"]) for i in st.session_state["cart"])
        shipping = 99.0 if subtotal > 0 else 0.0
        total = subtotal + shipping
        
        st.write(f"**Subtotal:** ₹{subtotal:,.2f}")
        st.write(f"**Shipping:** ₹{shipping:,.2f}")
        st.markdown("---")
        st.markdown(f"### **Total: ₹{total:,.2f}**")
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Route to your 8_Checkout.py page instead of clearing the cart directly here
        if st.button("Proceed to Checkout 💳", type="primary", use_container_width=True):
            st.switch_page("pages/8_Checkout.py")
        
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("Add to Bag"):
    # Your code to add the item to the cart session state...
    
    # Show the luxury toast notification
            st.toast("Successfully added to your shopping bag! 🛍️", icon="✨")