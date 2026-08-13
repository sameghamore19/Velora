import streamlit as st

st.set_page_config(page_title="Wishlist - Velora", page_icon="❤️", layout="wide")

st.title("❤️ Your Wishlist")
st.markdown("---")

if "wishlist" not in st.session_state or len(st.session_state["wishlist"]) == 0:
    st.info("Your wishlist is empty. Browse products and click the heart icon to save your favorites!")
else:
    cols = st.columns(3)
    for i, item in enumerate(st.session_state["wishlist"]):
        with cols[i % 3]:
            with st.container(border=True):
                st.image(item["image"], use_container_width=True)
                st.markdown(f"**{item['brand']}**")
                st.markdown(f"### {item['name']}")
                st.markdown(f"**₹{item['price']}**")
                
                if st.button("Remove", key=f"remove_wish_{item['id']}", use_container_width=True):
                    st.session_state["wishlist"] = [w for w in st.session_state["wishlist"] if w["id"] != item["id"]]
                    st.rerun()