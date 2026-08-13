import streamlit as st
import random
import string
from components import navbar

# 1. Page Configuration
st.set_page_config(
    page_title="VELORA | Checkout",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Render Navbar
navbar.navbar()

# 3. Luxury Styling
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    .checkout-container {
        background: #FFFFFF;
        border: 1px solid #E2DACF;
        border-radius: 16px;
        padding: 35px 30px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.04);
        margin-bottom: 30px;
    }
    .checkout-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 24px;
        font-weight: 700;
        color: #1A1A1A;
        letter-spacing: 2px;
        margin-bottom: 20px;
    }
    .summary-row {
        display: flex;
        justify-content: space-between;
        margin-bottom: 12px;
        color: #555555;
        font-size: 14px;
    }
    .summary-total {
        display: flex;
        justify-content: space-between;
        margin-top: 20px;
        padding-top: 15px;
        border-top: 1px solid #EAE5DE;
        font-weight: 700;
        color: #1A1A1A;
        font-size: 18px;
    }
    .success-box {
        text-align: center;
        background: #FFFFFF;
        border: 1px solid #E2DACF;
        border-radius: 20px;
        padding: 50px 30px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.05);
        max-width: 600px;
        margin: 40px auto;
    }
</style>
""", unsafe_allow_html=True)

# Ensure Cart Exists
if "cart" not in st.session_state:
    st.session_state["cart"] = []

cart = st.session_state["cart"]

# Check if order was successfully placed
if st.session_state.get("order_placed", False):
    order_id = st.session_state.get("last_order_id", "VL-98421")
    
    st.markdown(f"""
        <div class="success-box">
            <div style="font-size: 48px; margin-bottom: 10px;">✨</div>
            <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 28px; font-weight: 700; color: #1A1A1A; margin-bottom: 10px;">ORDER CONFIRMED</div>
            <p style="color: #8C7B6B; font-size: 13px; text-transform: uppercase; letter-spacing: 3px; margin-bottom: 25px;">Thank you for shopping with Velora</p>
            <p style="color: #555555; font-size: 15px; margin-bottom: 20px;">
                Your order <b>#{order_id}</b> has been successfully placed and is now being meticulously prepared for shipment.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col_btn1, col_btn2, col_btn3 = st.columns([1, 1.5, 1])
    with col_btn2:
        if st.button("CONTINUE SHOPPING", use_container_width=True):
            st.session_state["order_placed"] = False
            st.switch_page("pages/2_Shop.py")

elif not cart:
    st.markdown("""
        <div style="text-align: center; padding: 60px 20px;">
            <div style="font-family: 'Playfair Display', Georgia, serif; font-size: 26px; color: #1A1A1A; margin-bottom: 15px;">Your Cart is Empty</div>
            <p style="color: #666; margin-bottom: 25px;">Add items to your cart before proceeding to checkout.</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_c1, col_c2, col_c3 = st.columns([1, 1, 1])
    with col_c2:
        if st.button("RETURN TO SHOP", use_container_width=True):
            st.switch_page("pages/2_Shop.py")

else:
    # Calculate Totals
    subtotal = sum(item.get("price", 0) * item.get("qty", 1) for item in cart)
    shipping = 15.00 if subtotal < 200 and subtotal > 0 else 0.00
    tax = subtotal * 0.08
    total = subtotal + shipping + tax

    col_form, col_summary = st.columns([1.5, 1], gap="large")

    with col_form:
        st.markdown('<div class="checkout-container">', unsafe_allow_html=True)
        st.markdown('<div class="checkout-title">SHIPPING & PAYMENT</div>', unsafe_allow_html=True)
        
        with st.form("checkout_form"):
            st.subheader("Shipping Details")
            full_name = st.text_input("Full Name", value=st.session_state.get("user_email", ""))
            address = st.text_input("Street Address", placeholder="123 Luxury Ave, Suite 4B")
            
            col_city, col_postal = st.columns(2)
            with col_city:
                city = st.text_input("City", placeholder="New York")
            with col_postal:
                postal = st.text_input("Postal Code", placeholder="10001")
                
            st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
            st.subheader("Payment Method")
            pay_method = st.radio("Select Payment Option", ["Credit / Debit Card", "Apple Pay", "Cash on Delivery"])
            
            if pay_method == "Credit / Debit Card":
                card_num = st.text_input("Card Number", placeholder="•••• •••• •••• ••••")
                col_exp, col_cvv = st.columns(2)
                with col_exp:
                    exp = st.text_input("Expires", placeholder="MM/YY")
                with col_cvv:
                    cvv = st.text_input("CVV", type="password", placeholder="123")
            
            st.markdown("<div style='height: 15px;'></div>", unsafe_allow_html=True)
            place_order = st.form_submit_button("PLACE ORDER NOW", use_container_width=True)
            
            if place_order:
                if full_name and address and city and postal:
                    # Generate random order ID
                    chars = string.ascii_uppercase + string.digits
                    generated_id = "VL-" + "".join(random.choices(chars, k=5))
                    
                    st.session_state["last_order_id"] = generated_id
                    st.session_state["order_placed"] = True
                    st.session_state["cart"] = []  # Clear cart
                    st.rerun()
                else:
                    st.error("Please complete all required shipping fields.")
                    
        st.markdown('</div>', unsafe_allow_html=True)

    with col_summary:
        st.markdown('<div class="checkout-container">', unsafe_allow_html=True)
        st.markdown('<div class="checkout-title">ORDER SUMMARY</div>', unsafe_allow_html=True)
        
        for item in cart:
            item_name = item.get("name", "Product")
            item_qty = item.get("qty", 1)
            item_price = item.get("price", 0) * item_qty
            st.markdown(f"""
                <div class="summary-row">
                    <span>{item_name} (x{item_qty})</span>
                    <span>${item_price:,.2f}</span>
                </div>
            """, unsafe_allow_html=True)
            
        st.markdown(f"""
            <div class="summary-row" style="margin-top: 15px; border-top: 1px solid #EAE5DE; padding-top: 15px;">
                <span>Subtotal</span>
                <span>${subtotal:,.2f}</span>
            </div>
            <div class="summary-row">
                <span>Shipping</span>
                <span>{"FREE" if shipping == 0 else f"${shipping:,.2f}"}</span>
            </div>
            <div class="summary-row">
                <span>Estimated Tax</span>
                <span>${tax:,.2f}</span>
            </div>
            <div class="summary-total">
                <span>Total</span>
                <span>${total:,.2f}</span>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)