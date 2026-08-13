import streamlit as st
import pandas as pd
from pathlib import Path

# Base project path
BASE = Path(__file__).resolve().parent.parent

@st.cache_data
def load_association_rules(path):
    return pd.read_csv(path)

def get_recommendations(product_name, df, top_n=4):
    """
    1. First checks association_rules.csv (Apriori ML model).
    2. If no rule exists, falls back to same Category items.
    3. If still empty, shows other products in the catalog.
    """
    rules_path = BASE / "data" / "association_rules.csv"
    
    if rules_path.exists():
        try:
            rules_df = load_association_rules(rules_path)
            matches = rules_df[rules_df['antecedents'].astype(str).str.contains(product_name, case=False, na=False)]
            
            if not matches.empty:
                rec_names = matches['consequents'].tolist()
                recs = df[df['Product_Name'].isin(rec_names)]
                if not recs.empty:
                    return recs.head(top_n)
        except Exception:
            pass

    current_item = df[df['Product_Name'] == product_name]
    
    if not current_item.empty:
        cat = current_item.iloc[0].get('Category', '')
        recs = df[(df['Category'] == cat) & (df['Product_Name'] != product_name)]
        if len(recs) > 0:
            return recs.head(top_n)

    return df[df['Product_Name'] != product_name].head(top_n)