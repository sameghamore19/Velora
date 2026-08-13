import streamlit as st
from components import navbar

# 1. Page Configuration
st.set_page_config(
    page_title="VELORA | Account",
    page_icon="👤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. State Initialization
if "is_logged_in" not in st.session_state:
    st.session_state["is_logged_in"] = False

if "user_email" not in st.session_state:
    st.session_state["user_email"] = ""

# 3. Render Navbar
navbar.navbar()

# 4. Style Streamlit's native column block to look like a high-end luxury card
st.markdown("""
<style>
    .stApp {
        background-color: #FAF8F5;
    }
    
    /* Turn Streamlit's container block into a beautiful styled luxury card */
    [data-testid="column"] > div > div > div[data-testid="stVerticalBlock"] {
        background: #FFFFFF !important;
        border: 1px solid #E2DACF !important;
        border-radius: 20px !important;
        padding: 40px 35px !important;
        box-shadow: 0 15px 35px rgba(0,0,0,0.06) !important;
    }

    .auth-brand {
        text-align: center;
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 28px;
        font-weight: 700;
        color: #1A1A1A;
        letter-spacing: 2px;
        margin-bottom: 5px;
    }
    
    .auth-subtitle {
        text-align: center;
        font-size: 13px;
        color: #8C7B6B;
        text-transform: uppercase;
        letter-spacing: 3px;
        margin-bottom: 25px;
    }

    /* Customizing Tabs inside the card */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        justify-content: center;
        border-bottom: 1px solid #EAE5DE;
        padding-bottom: 10px;
        margin-bottom: 25px;
    }

    .stTabs [data-baseweb="tab"] {
        height: 38px;
        background-color: transparent;
        border-radius: 4px;
        color: #666666;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .stTabs [aria-selected="true"] {
        background-color: #FAF8F5 !important;
        color: #1A1A1A !important;
        border: 1px solid #E2DACF !important;
    }
</style>
""", unsafe_allow_html=True)

# 5. Check Logged-In State
if st.session_state["is_logged_in"]:
    _, center_col, _ = st.columns([1, 1.2, 1])
    with center_col:
        st.markdown(f"""
            <div class="auth-brand">VELORA ACCOUNT</div>
            <div class="auth-subtitle">WELCOME BACK</div>
            <p style="text-align: center; color: #555555; margin-bottom: 25px;">
                You are currently signed in as <b>{st.session_state['user_email']}</b>.
            </p>
        """, unsafe_allow_html=True)
        
        if st.button("SIGN OUT", use_container_width=True):
            st.session_state["is_logged_in"] = False
            st.session_state["user_email"] = ""
            st.rerun()

else:
    # Centered single column container that wraps everything inside that styled card box
    _, center_col, _ = st.columns([1, 1.3, 1])
    
    with center_col:
        tab_signin, tab_signup = st.tabs(["Sign In", "Create Account"])
        
        with tab_signin:
            st.markdown("""
                <div class="auth-brand">WELCOME BACK</div>
                <div class="auth-subtitle">SIGN IN TO YOUR ACCOUNT</div>
            """, unsafe_allow_html=True)
            
            with st.form("signin_form"):
                email = st.text_input("Email Address", placeholder="name@example.com")
                password = st.text_input("Password", type="password", placeholder="••••••••")
                st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
                submit_in = st.form_submit_button("SIGN IN", use_container_width=True)
                
                if submit_in:
                    if email and password:
                        st.session_state["is_logged_in"] = True
                        st.session_state["user_email"] = email
                        st.success("Successfully signed in!")
                        st.switch_page("app.py")
                    else:
                        st.error("Please fill in all fields.")
                        
        with tab_signup:
            st.markdown("""
                <div class="auth-brand">CREATE ACCOUNT</div>
                <div class="auth-subtitle">JOIN THE VELORA ECOSYSTEM</div>
            """, unsafe_allow_html=True)
            
            with st.form("signup_form"):
                name = st.text_input("Full Name", placeholder="Victoria Secret")
                email_up = st.text_input("Email Address", placeholder="name@example.com")
                password_up = st.text_input("Password", type="password", placeholder="••••••••")
                st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)
                submit_up = st.form_submit_button("CREATE ACCOUNT", use_container_width=True)
                
                if submit_up:
                    if name and email_up and password_up:
                        st.session_state["is_logged_in"] = True
                        st.session_state["user_email"] = email_up
                        st.success("Account created successfully!")
                        st.switch_page("app.py")
                    else:
                        st.error("Please fill in all fields.")