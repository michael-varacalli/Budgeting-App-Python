import pandas as pd
import plotly.express as px
import streamlit as st
from database import *

# ---------------
# Database Setup
# ---------------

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

# ---------------
# New Category
# ---------------

st.subheader("New Category")

New_Category_Input = st.text_input("New Category")

if st.button("Add Category"):
    add_category("finance", "categories", New_Category_Input)

# ---------------
# Database Inputs
# ---------------

categories = get_categories("finance", "categories")

category_list = categories["category"].tolist()

types = ["Income", "Expense"]

Type_input = st.selectbox("Type", types)
Category_input = st.selectbox("Category", category_list)
Amount_input = st.number_input("Amount", min_value=0.0)
Date_input = st.date_input("Date")
date = str(Date_input)

# ---------------
# UI Display
# ---------------

if st.button("Add Transaction"):
    add_transaction(
        "finance", "transactions", Type_input, Category_input, Amount_input, date
    )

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

# ---------------
# Dashboard
# ---------------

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

# ---------------
# Bar Chart
# ---------------

expense_totals = expenses.groupby("category", as_index=False)["amount"].sum()

st.subheader("Expense Totals")
fig = px.bar(expense_totals, x="category", y="amount", title="Expenses by Category")

st.plotly_chart(fig, use_container_width=True)
st.set_page_config(page_title="Finance Dashboard", layout="wide")
