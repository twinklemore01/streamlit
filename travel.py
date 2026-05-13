import streamlit as st
import datetime
import pandas as pd
import numpy as np

# CONFIG AND TITLE
st.set_page_config(page_title="Investment & Travel Planner", layout="wide")

st.title("🌍 Investment & Travel Planner")
st.divider()
st.header("Plan Your Dream Vacation ✈️ And Smart Investment 💰")
st.write("Welcome to the **Smart Planning Portal** 🚀 where you can *analyze, plan, and invest wisely*.")

# WELCOME MSG
st.success("✅ Welcome to the portal! Start exploring your plan.")
st.divider()

# SIDEBAR
st.sidebar.title("⚙️ User Preferences")

user_level = st.sidebar.radio(
    "Select your User Level 👶",
    ("Beginner 👶", "Intermediate 👨‍💼", "Advanced 👨‍🎓")
)

continent = st.sidebar.selectbox(
    "Select Target Continent 🌍",
    ("Asia", "Europe", "Africa", "North America", "South America")
)

interests = st.sidebar.multiselect(
    "Select your Interests 🎯",
    ["Tech 💻", "Finance 💰", "Travel ✈️", "Food 🍔"]
)

budget = st.sidebar.slider(
    "Investment Budget 💰",
    min_value=0,
    max_value=10000,
    value=1000
)

# handle no interest selected
if not interests:
    st.sidebar.warning("⚠️ Please select at least one interest")


# COLUMNS
c1, c2 = st.columns(2)

# date input
start_date = c1.date_input(
    "📅 Project Start Date",
    datetime.date.today()
)

# show budget in main area also
c2.metric("💰 Selected Budget", f"₹ {budget}")

# warning if budget is 0
if budget == 0:
    st.warning("⚠️ Budget is 0. Please increase it to proceed.")

st.divider()


# Temporal & Data Handling
np.random.seed(42)

data = pd.DataFrame({
    "Date 📆": pd.date_range(start="2025-01-01", periods=20),
    "Category 🌍": np.random.choice(["Asia", "Europe", "Africa"], 20),
    "Amount 💰": np.random.randint(100, 1000, 20),
    "Status ✅": np.random.choice(["Approved", "Pending", "Rejected"], 20),
    "Growth 📈": np.random.uniform(1.0, 10.0, 20)
})

# filter based on continent
st.subheader("📊 Financial Data")

# interactive dataframe
filtered_data = data[data["Category 🌍"] == continent]

if filtered_data.empty:
    st.info(" ℹ️ No data available for selected continent 🌍 .")
else:
    st.dataframe(filtered_data, use_container_width=True)
st.divider()


# LOGIC & FEEDBACK
name = st.text_input("👤 Enter your Name")

if st.button("🚀 Process Report"):

    if budget == 0:
        st.info("ℹ️ Cannot process report with zero budget")

    else:
        daily_budget = budget / 30

        st.write(f"📌 User **{name}** wants to travel to **{continent}** starting **{start_date}**.")
        st.write(f"💰 Daily Budget: ₹ {round(daily_budget, 2)}")

    st.balloons()
    t.toast("🎉 Task Completed!")
