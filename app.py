import streamlit as st
import pandas as pd
<<<<<<< HEAD

# Initialize session state
if "patients" not in st.session_state:
    st.session_state["patients"] = []

st.title("🧾 Patient Payment Tracker")

# Form to add patient
with st.form("add_patient"):
    name = st.text_input("Patient Name")
    payment = st.number_input("Amount Paid (₱)", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Add Payment")
    if submitted and name:
        st.session_state["patients"].append({"Name": name, "Amount": payment})
        st.success(f"Added {name} - ₱{payment:.2f}")

# Show patient table
if st.session_state["patients"]:
    df = pd.DataFrame(st.session_state["patients"])
    st.write("### Patient List")
    st.dataframe(df)

    # Dropdown to delete a wrong entry
    delete_index = st.selectbox(
        "🗑️ Select an entry to delete",
        options=range(len(df)),
        format_func=lambda x: f"{df.iloc[x]['Name']} – ₱{df.iloc[x]['Amount']:.2f}"
    )
    if st.button("Delete Selected Entry"):
        removed = st.session_state["patients"].pop(delete_index)
        st.warning(f"Deleted {removed['Name']} (₱{removed['Amount']:.2f})")

    # Total
    total = sum(p["Amount"] for p in st.session_state["patients"])
    st.markdown(f"💰 **Total Collected:** ₱{total:,.2f}")

from datetime import datetime

# Initialize session state
if "patients" not in st.session_state:
    st.session_state.patients = []

st.title("🧾 Patient Payment Tracker")

# Input fields
name = st.text_input("Patient Name")
amount = st.number_input("Amount Paid (₱)", min_value=0.0, format="%.2f")

# Date input defaults to now
default_date = datetime.now()
date_input = st.date_input("Payment Date", value=default_date)
time_input = st.time_input("Payment Time", value=default_date.time())

# Combine date and time
payment_datetime = datetime.combine(date_input, time_input)

if st.button("Add Payment"):
    if name and amount > 0:
        st.session_state.patients.append({
            "Name": name,
            "Amount": amount,
            "Date": payment_datetime.strftime("%Y-%m-%d %H:%M:%S")
        })
        st.success(f"Added {name} - ₱{amount:.2f} on {payment_datetime.strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        st.error("Please enter both patient name and amount.")

# Show patient list
if st.session_state.patients:
    df = pd.DataFrame(st.session_state.patients)
    st.subheader("📋 Patient List")
    st.dataframe(df)

    # Show total
    total = df["Amount"].sum()
    st.subheader(f"💰 Total Collected: ₱{total:.2f}")

    # Delete option
    to_delete = st.selectbox("🗑️ Select an entry to delete", df.index)
    if st.button("Delete Selected Entry"):
        st.session_state.patients.pop(to_delete)
        st.success("Entry deleted!")
>>>>>>> e7edba2 (Added editable date/time for payments)
