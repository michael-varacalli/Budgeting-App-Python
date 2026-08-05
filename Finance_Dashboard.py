import pandas as pd
import streamlit as st
from database import *

columns = [
    ("type", "TEXT"),
    ("category", "TEXT"),
    ("amount", "REAL"),
    ("date", "TEXT"),
]

columns2 = [
    ("category", "TEXT"),
]

database_create("finance", "transactions", columns)
database_create("finance", "categories", columns2)

# new category

st.subheader("New Category")

NC = new_category = st.text_input("New Category")

if st.button("Add Category"):
    add_category("finance", "categories", NC)

# --------------------------------------------

categories = get_categories("finance", "categories")

category_list = categories["category"].tolist()

types = ["Income", "Expense"]

T = st.selectbox("Type", types)
C = st.selectbox("Category", category_list)
A = st.number_input("Amount", min_value=0.0)
D = st.date_input("Date")
date = str(D)


if st.button("Add Transaction"):
    add_transaction("finance", "transactions", T, C, A, date)

    st.success("Transaction added!")

st.subheader("Transactions")

df = get_transactions("finance", "transactions")

expenses = df[df["type"] == "Expense"]
income = df[df["type"] == "Income"]

left, right = st.columns(2)

with left:
    st.subheader("Expenses")
    st.dataframe(expenses.style.format({"amount": "${:,.2f}"}))

with right:
    st.subheader("Income")
    st.dataframe(income.style.format({"amount": "${:,.2f}"}))

total_expenses = expenses["amount"].sum()
total_income = income["amount"].sum()
net_total = total_income - total_expenses

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Total Income", f"${total_income:,.2f}")
with c2:
    st.metric("Total Expenses", f"${total_expenses:,.2f}")
with c3:
    st.metric("Net Total", f"${net_total:,.2f}")
