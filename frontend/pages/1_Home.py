import streamlit as st
from pathlib import Path
from components import navbar

# Define Root Path for Cloud & Local deployment
ROOT = Path(__file__).resolve().parent.parent.parent

st.set_page_config(
    page_title="VELORA | Home",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

navbar.navbar()

# Scoped CSS: Only style the button inside the specific layout block, leaving everything else clean
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    
    [data-testid="stImage"] {
        border-radius: 18px !important;
        overflow: hidden !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.06);
        transition: transform 0.4s ease, box-shadow 0.4s ease;
    }
    
    [data-testid="stImage"] img {
        border-radius: 18px !important;
        object-fit: cover !important;
        height: 480px !important;
        width: 100% !important;
        transition: transform 0.5s ease !important;
    }
    
    [data-testid="stImage"]:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 35px rgba(0,0,0,0.12);
    }
    
    [data-testid="stImage"]:hover img {
        transform: scale(1.03);
    }

    .hero-season {
        text-align: center;
        font-size: 13px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 5px;
        font-weight: 600;
        margin-top: 55px;
        margin-bottom: 12px;
    }
    
    .hero-heading {
        text-align: center;
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 54px;
        font-weight: 700;
        background: linear-gradient(135deg, #2C2620 0%, #8C7B6B 50%, #C5A880 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 4px;
        margin-bottom: 15px;
        text-transform: uppercase;
    }
    
    .hero-subtext {
        text-align: center;
        font-size: 16px;
        color: #555555;
        margin-bottom: 40px;
        font-weight: 300;
        letter-spacing: 1px;
    }

    /* Target ONLY the Explore Collection button column container */
    div.explore-btn-container button {
        background: linear-gradient(135deg, #C5A880 0%, #A88D63 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #D6BC96 !important;
        border-radius: 6px !important;
        font-size: 14px !important;
        font-weight: 600 !important;
        letter-spacing: 2.5px !important;
        padding: 16px 32px !important;
        text-transform: uppercase !important;
        box-shadow: 0 6px 20px rgba(197, 168, 128, 0.35) !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    div.explore-btn-container button:hover {
        background: linear-gradient(135deg, #B59870 0%, #987D53 100%) !important;
        color: #FFFFFF !important;
        border-color: #C5A880 !important;
        box-shadow: 0 8px 25px rgba(197, 168, 128, 0.5) !important;
        transform: translateY(-2px) !important;
    }
</style>
""", unsafe_allow_html=True)


# Top Editorial Images
col1, col2, col3 = st.columns(3, gap="large")

with col1:
    img1_path = ROOT / "frontend" / "assets" / "hero" / "hero1.jpg"
    st.image(str(img1_path), use_container_width=True)

with col2:
    img2_path = ROOT / "frontend" / "assets" / "hero" / "hero2.jpg"
    st.image(str(img2_path), use_container_width=True)

with col3:
    img3_path = ROOT / "frontend" / "assets" / "hero" / "hero3.jpg"
    st.image(str(img3_path), use_container_width=True)

# Hero Text Section
st.markdown("""
    <div class="hero-season">NEW SEASON 2026</div>
    <div class="hero-heading">ELEVATE YOUR STYLE</div>
    <div class="hero-subtext">Timeless fashion curated for modern lifestyles.</div>
""", unsafe_allow_html=True)

# Centered Button wrapped in a custom container class
c_left, c_center, c_right = st.columns([2, 1, 2])
with c_center:
    st.markdown('<div class="explore-btn-container">', unsafe_allow_html=True)
    if st.button("EXPLORE COLLECTION", use_container_width=True):
        st.switch_page("pages/2_Shop.py")
    st.markdown('</div>', unsafe_allow_html=True)