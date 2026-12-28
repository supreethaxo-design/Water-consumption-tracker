import streamlit as st
import pandas as pd

st.title("💧 Daily Water Consumption Tracker")
st.write("Track your daily water usage")

# Store water records
if "records" not in st.session_state:
    st.session_state.records = []

# User input
st.header("Enter Water Details")

name = st.text_input("Enter Your Name")

category = st.selectbox(
    "Select Water Usage",
    ["Drinking", "Cooking", "Bathing", "Washing", "Other"]
)

quantity = st.number_input(
    "Enter Water Quantity (Litres)",
    min_value=0,
    max_value=1000,
    value=10
)

# Add record
if st.button("Add Water Record"):
    if name and quantity > 0:
        st.session_state.records.append({
            "Name": name,
            "Category": category,
            "Quantity": quantity
        })
        st.success("Record added successfully!")
    else:
        st.error("Please enter your name and quantity.")

# Pandas DataFrame
df = pd.DataFrame(st.session_state.records)

if not df.empty:

    st.header("Water Consumption Dashboard")

    total = df["Quantity"].sum()
    average = df["Quantity"].mean()

    col1, col2 = st.columns(2)

    col1.metric("Total Water Used", f"{total} Litres")
    col2.metric("Average Usage", f"{average:.2f} Litres")

    st.subheader("Water Usage Records")
    st.dataframe(df)

    st.subheader("Category-wise Water Usage")

    chart = df.groupby("Category")["Quantity"].sum()
    st.bar_chart(chart)

    st.success("Highest Usage: " + chart.idxmax())

    csv = df.to_csv(index=False)

    st.download_button(
        "Download Water Report",
        csv,
        "water_report.csv",
        "text/csv"
    )

else:
    st.info("Please add your first water record.")
