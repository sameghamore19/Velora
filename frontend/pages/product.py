import streamlit as st
import pandas as pd
from pathlib import Path
from components.navbar import navbar

navbar()

st.title("📦 Product Catalogue")

ROOT = Path(__file__).resolve().parents[2]

df = pd.read_csv(ROOT / "data" / "products.csv")

st.write(f"### Total Products : {len(df)}")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)
st.divider()

st.caption(
    "© 2026 VELORA | Premium Fashion Store"
)