import plotly.express as px
from database import get_expense_totals

fig = px.bar(expense_totals, x="category", y="amount", title="Expenses by Category")
