import streamlit as st

def hero():

    st.markdown(
        """
        <style>

        .hero{
            background:#F8F5EF;
            border-radius:30px;
            padding:60px;
            margin-top:20px;
            margin-bottom:40px;
        }

        </style>

        <div class="hero">

        </div>

        """,
        unsafe_allow_html=True
    )