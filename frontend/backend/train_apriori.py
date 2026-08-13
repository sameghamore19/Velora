import os
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, association_rules

# ----------------------------
# Load Transactions
# ----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

transactions_path = os.path.join(BASE_DIR, "data", "transactions.csv")

transactions_df = pd.read_csv(transactions_path)

# ----------------------------
# Convert into basket format
# ----------------------------

basket = (
    transactions_df
    .groupby("Transaction_ID")["Product_Name"]
    .apply(list)
    .tolist()
)

# ----------------------------
# One-Hot Encoding
# ----------------------------

te = TransactionEncoder()

te_array = te.fit(basket).transform(basket)

basket_df = pd.DataFrame(
    te_array,
    columns=te.columns_
)

# ----------------------------
# Apriori Algorithm
# ----------------------------

frequent_itemsets = apriori(
    basket_df,
    min_support=0.001,
    use_colnames=True

)

# ----------------------------
# Association Rules
# ----------------------------

rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.1
)

# ----------------------------
# Save Rules
# ----------------------------

rules_path = os.path.join(
    BASE_DIR,
    "data",
    "association_rules.csv"
)

rules.to_csv(rules_path, index=False)

print("===================================")
print("Apriori Model Trained Successfully")
print("Rules Generated :", len(rules))
print("===================================")