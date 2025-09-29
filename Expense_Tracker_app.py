import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
import streamlit as st
from datetime import datetime

# Database setup
conn = sqlite3.connect("expenses.db")
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS expenses
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              amount REAL,
              category TEXT,
              date TEXT)''')
conn.commit()

# Streamlit UI
st.title("💰 Personal Expense Tracker")

amount = st.number_input("Enter amount", min_value=1.0)
category = st.selectbox("Select category", ["Food", "Travel", "Shopping", "Other"])
if st.button("Add Expense"):
    c.execute("INSERT INTO expenses (amount, category, date) VALUES (?,?,?)",
              (amount, category, datetime.now().strftime("%Y-%m-%d")))
    conn.commit()
    st.success("Expense added!")

# Show expenses
df = pd.read_sql("SELECT * FROM expenses", conn)
st.write(df)

# Show chart
if not df.empty:
    chart = df.groupby("category")["amount"].sum()
    st.bar_chart(chart)
