import pandas as pd
import plotly.express as px
import streamlit as st
from database import *

st.set_page_config(page_title="Finance Dashboard", layout="wide")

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

columns3 = [
    ("transaction_id", "INTEGER"),
    ("category", "TEXT UNIQUE"),
    ("amount", "REAL"),
]


database_create("finance", "transactions", columns)
database_create("finance", "categories", columns2)
database_create("finance", "budgets", columns3)

df = get_transactions("finance", "transactions")

expenses = df[df["type"] == "Expense"]
income = df[df["type"] == "Income"]

df2 = get_budgets("finance", "budgets")
budget = df2[["category", "amount"]]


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
    st.metric("Net Total Saved", f"${net_total:,.2f}")


# ---------------
# Bar Chart
# ---------------

expense_totals = expenses.groupby("category", as_index=False)["amount"].sum()

st.subheader("Expense Totals")
fig = px.bar(
    expense_totals,
    x="category",
    y="amount",
    title="Expenses by Category",
    text_auto=".2f",
)

fig_pie = px.pie(
    expense_totals,
    names="category",
    values="amount",
    title="Expenses by Category Pie Chart",
)
st.plotly_chart(fig, use_container_width=True)
st.plotly_chart(fig_pie, use_container_width=True)


# ---------------
# UI Display
# ---------------

st.subheader("Transactions")


left, right = st.columns(2)

with left:
    st.subheader("Expenses")
    st.dataframe(expenses.style.format({"amount": "${:,.2f}"}))

with right:
    st.subheader("Income")
    st.dataframe(income.style.format({"amount": "${:,.2f}"}))

st.subheader("Budget")
st.dataframe(budget.style.format({"amount": "${:,.2f}"}))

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

if st.button("Add Transaction"):
    add_transaction(
        "finance", "transactions", Type_input, Category_input, Amount_input, date
    )

    st.success("Transaction added!")

# ---------------
# New Category
# ---------------

st.subheader("New Category")

New_Category_Input = st.text_input("New Category")

if st.button("Add Category"):
    add_category("finance", "categories", New_Category_Input)

# ---------------
# Delete Transaction
# ---------------
st.subheader("Delete Transaction")

transaction_id = st.number_input("Transaction ID", min_value=0)

if st.button("Delete Transaction"):
    remove_transaction("finance", "transactions", transaction_id)
    st.success("Transaction deleted!")

# ---------------
# Budget
# ---------------
st.subheader("Budget")

Category_input2 = st.selectbox("Category", category_list, key="budget_category")
Amount_input2 = st.number_input("Amount", min_value=0.0, key="budget_amount")
if st.button("Set Budget"):
    add_budget("finance", "budgets", Category_input2, Amount_input2)
    st.success("Budget set!")
