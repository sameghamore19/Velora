import streamlit as st
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(BASE_DIR))

from frontend.backend.recommendation import get_recommendations

def recommendation_section(product_name, df):
    st.markdown("---")
    st.subheader("✨ Complete the Look")

    recommendations = get_recommendations(product_name, df)

    if len(recommendations) == 0:
        st.info("No recommendations available.")
        return

    cols = st.columns(min(4, len(recommendations)))

    for i, (_, row) in enumerate(recommendations.iterrows()):
        with cols[i % len(cols)]:
            with st.container(border=True):
                st.markdown(f"### {row.get('Product_Name')}")
                
                # Unique key mapping to prevent glitching/state collision
                prod_id = row.get('Product_ID', i)
                if st.button("View", key=f"rec_view_{prod_id}_{i}", use_container_width=True):
                    st.session_state["selected_product_id"] = prod_id
                    st.rerun()