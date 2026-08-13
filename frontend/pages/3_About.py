import streamlit as st
from components import navbar

# 1. Page Config
st.set_page_config(
    page_title="VELORA | Our Story",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Render Navbar
navbar.navbar()

# 3. Custom Styling (Velora Luxury Editorial Theme)
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    
    /* Hero Banner Styling */
    .about-hero {
        text-align: center;
        padding: 40px 20px 30px;
    }
    .about-subtitle {
        font-size: 12px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 3px;
        font-weight: 600;
        margin-bottom: 10px;
    }
    .about-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 46px;
        font-weight: 700;
        color: #1A1A1A;
        margin-bottom: 15px;
    }
    .about-lead {
        font-size: 18px;
        color: #555555;
        max-width: 750px;
        margin: 0 auto;
        line-height: 1.6;
        font-weight: 300;
    }

    /* Editorial Text Section */
    .story-heading {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 30px;
        font-weight: 600;
        color: #1A1A1A;
        margin-bottom: 15px;
    }
    .story-text {
        font-size: 15px;
        color: #4A4A4A;
        line-height: 1.8;
        margin-bottom: 20px;
    }

    /* Cards & Stats */
    .value-card {
        background-color: #FFFFFF;
        border-radius: 12px;
        padding: 30px 20px;
        border: 1px solid #E2DACF;
        text-align: center;
        height: 100%;
        transition: transform 0.3s ease;
    }
    .value-icon {
        font-size: 28px;
        margin-bottom: 15px;
    }
    .value-title {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 20px;
        font-weight: 600;
        color: #1A1A1A;
        margin-bottom: 10px;
    }
    .value-desc {
        font-size: 13px;
        color: #666666;
        line-height: 1.6;
    }

    .stat-number {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 40px;
        font-weight: 700;
        color: #8C7B6B;
    }
    .stat-label {
        font-size: 12px;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #1A1A1A;
        font-weight: 600;
    }

    [data-testid="stImage"] img {
        border-radius: 12px;
        object-fit: cover !important;
    }
</style>
""", unsafe_allow_html=True)

# 4. Hero Section
st.markdown("""
<div class="about-hero">
    <div class="about-subtitle">Crafting Timeless Elegance</div>
    <h1 class="about-title">THE HOUSE OF VELORA</h1>
    <p class="about-lead">
        Where modern minimal design meets intelligent recommendation engineering. 
        Curated for those who appreciate refined aesthetics and effortless style.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 5. Editorial Brand Story Section (Text + Image Side-by-Side)
col_img, col_story = st.columns([1, 1], gap="large")

with col_img:
    st.image(
        "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=800&q=80", 
        use_container_width=True,
        caption="VELORA Autumn/Winter Editorial"
    )

with col_story:
    st.markdown("<div class='story-heading'>Redefining Luxury E-Commerce</div>", unsafe_allow_html=True)
    st.markdown("""
    <p class='story-text'>
        Founded with a vision to redefine online luxury shopping, <b>VELORA</b> blends hand-picked high fashion with cutting-edge artificial intelligence. 
        We believe that discovery should feel tailored, intuitive, and personal.
    </p>
    <p class='story-text'>
        Every garment in our catalog is carefully selected for quality, drape, and durability. Behind the scenes, our <b>Apriori Market Basket Engine</b> analyzes complementary styling patterns to present recommendations that effortlessly match your personal aesthetic.
    </p>
    """, unsafe_allow_html=True)
    
    # Impact Stats Row
    s1, s2, s3 = st.columns(3)
    with s1:
        st.markdown("<div class='stat-number'>100%</div><div class='stat-label'>Ethical Sourcing</div>", unsafe_allow_html=True)
    with s2:
        st.markdown("<div class='stat-number'>50k+</div><div class='stat-label'>Happy Clients</div>", unsafe_allow_html=True)
    with s3:
        st.markdown("<div class='stat-number'>99.8%</div><div class='stat-label'>Match Precision</div>", unsafe_allow_html=True)

st.markdown("<br><hr style='border: none; border-top: 1px solid #EAE5DE; margin: 40px 0;'><br>", unsafe_allow_html=True)

# 6. Core Pillars / Values Section
st.markdown("<h2 style='font-family: \"Playfair Display\", serif; text-align: center; font-size: 32px; margin-bottom: 30px;'>OUR CORE PILLARS</h2>", unsafe_allow_html=True)

v1, v2, v3 = st.columns(3, gap="large")

with v1:
    st.markdown("""
    <div class="value-card">
        <div class="value-icon">✨</div>
        <div class="value-title">Curated Quality</div>
        <div class="value-desc">We work exclusively with ethical textile artisans to bring you apparel that stands the test of time in both durability and style.</div>
    </div>
    """, unsafe_allow_html=True)

with v2:
    st.markdown("""
    <div class="value-card">
        <div class="value-icon">🤖</div>
        <div class="value-title">Smart Matching</div>
        <div class="value-desc">Powered by association rule mining algorithms that pair textures, colors, and cuts to elevate your wardrobe effortlessly.</div>
    </div>
    """, unsafe_allow_html=True)

with v3:
    st.markdown("""
    <div class="value-card">
        <div class="value-icon">🌿</div>
        <div class="value-title">Sustainably Minded</div>
        <div class="value-desc">Minimizing waste through eco-friendly packaging and small-batch production runs designed to combat fast fashion overconsumption.</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# 7. Call To Action Footer
st.markdown("""
<div style="background-color: #1A1A1A; color: #FFFFFF; padding: 40px; border-radius: 12px; text-align: center;">
    <h3 style="font-family: 'Playfair Display', serif; font-size: 28px; margin-bottom: 10px;">Ready to Elevate Your Style?</h3>
    <p style="color: #CCCCCC; font-size: 14px; margin-bottom: 25px;">Explore our latest arrivals hand-picked for the season.</p>
</div>
""", unsafe_allow_html=True)

c_left, c_btn, c_right = st.columns([2, 1, 2])
with c_btn:
    if st.button("Explore Shop 🛍️", type="primary", use_container_width=True):
        st.switch_page("pages/2_Shop.py")