import streamlit as st
from components import navbar

st.set_page_config(
    page_title="VELORA | Welcome",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Render Navbar
navbar.navbar()

# Clean Welcome Screen
st.markdown("""
<div style="text-align: center; padding: 100px 20px;">
    <h1 style="font-family: 'Playfair Display', serif; font-size: 52px; color: #1A1A1A;">VELORA</h1>
    <p style="font-size: 18px; color: #8C7B6B; letter-spacing: 3px; margin-bottom: 30px;">INTELLIGENT LUXURY BOUTIQUE</p>
</div>
""", unsafe_allow_html=True)

col1, col_center, col2 = st.columns([1.5, 1, 1.5])
with col_center:
    if st.button("Enter Store 🛍️", type="primary", use_container_width=True):
        st.switch_page("pages/1_Home.py")