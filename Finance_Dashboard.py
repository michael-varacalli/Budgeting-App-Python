import pandas as pd
import streamlit as st
from database import *

columns = [("category", "TEXT UNIQUE"), ("amount", "REAL"), ("date", "TEXT")]

columns2 = [
    ("category", "TEXT"),
]

database_create("finance", "transactions", columns)
database_create("finance", "categories", columns2)

# new category

st.subheader("New Category")

NC = new_category = st.text_input("New Category")

if st.button("Add Category"):
    add_categories("finance", "categories", NC)

# --------------------------------------------

categories = get_categories("finance", "categories")

category_list = categories["category"].tolist()

C = st.selectbox("Category", category_list)
A = st.number_input("Amount", min_value=0.0)
D = st.date_input("Date")
date = str(D)


if st.button("Add Transaction"):
    add_transaction("finance", "transactions", C, A, date)

    st.success("Transaction added!")

st.subheader("Transactions")

df = get_transactions("finance", "transactions")

st.dataframe(df.style.format({"amount": "${:,.2f}"}))
