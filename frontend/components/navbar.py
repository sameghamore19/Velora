import streamlit as st
def navbar():
    # Hide sidebar & apply smooth navbar styling
    st.markdown("""
    <style>
        [data-testid="stSidebar"], 
        section[data-testid="stSidebar"] {
            display: none !important;
        }

        .main .block-container {
            padding-top: 1rem !important;
            padding-left: 3rem !important;
            padding-right: 3rem !important;
        }

        /* Navbar Layout */
        /*
        div[data-testid="stHorizontalBlock"] {
            align-items: center !important;
            background-color: #FAF8F5;
            padding: 10px 20px;
            border-bottom: 1px solid #EAE5DE;
            margin-bottom: 25px;
            border-radius: 8px;
        /*S 
        }

        /* Brand Title */
        .brand-logo {
            font-size: 24px;
            font-weight: 700;
            letter-spacing: 5px;
            color: #1A1A1A;
            font-family: 'Playfair Display', Georgia, serif;
        }

        /* Clean Text Styling for Navbar Buttons */
        div[data-testid="stHorizontalBlock"] button {
            background-color: transparent !important;
            border: none !important;
            color: #4A4A4A !important;
            font-size: 13px !important;
            letter-spacing: 2px !important;
            font-weight: 600 !important;
            text-transform: uppercase !important;
            box-shadow: none !important;
            padding: 5px 10px !important;
        }

        div[data-testid="stHorizontalBlock"] button:hover {
            color: #968051 !important;
            background-color: transparent !important;
        }
    </style>
    """, unsafe_allow_html=True)

    # Initialize cart state if missing
    if "cart" not in st.session_state:
        st.session_state["cart"] = []

    cart_count = sum(item.get("qty", 1) for item in st.session_state["cart"])

    # Define columns right here before using them
    col_logo, c_home, c_shop, c_about, c_cart, c_user, c_admin = st.columns([2.5, 1, 1, 1, 1.2, 0.8, 1])

    with col_logo:
        st.markdown("<div class='brand-logo'>VELORA</div>", unsafe_allow_html=True)

    with c_home:
        if st.button("HOME", key="nav_home"):
            st.switch_page("app.py")

    with c_shop:
        if st.button("SHOP", key="nav_shop"):
            st.switch_page("pages/2_Shop.py")

    with c_about:
        if st.button("ABOUT", key="nav_about"):
            st.switch_page("pages/3_About.py")

    with c_cart:
        if st.button(f"🛍️ CART ({cart_count})", key="nav_cart"):
            st.switch_page("pages/4_Cart.py")

    with c_user:
        if st.button("👤", key="nav_user"):
            st.switch_page("pages/7_Login.py")

    with c_admin:
        if st.button("ADMIN", key="nav_admin"):
            st.switch_page("pages/5_Admin.py")