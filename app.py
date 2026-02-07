# app.py

import streamlit as st
from datetime import datetime
import math

st.set_page_config(page_title="Hotel Invoice Generator", layout="wide")

st.title("🏨 Hotel Automatic Invoice Generator")


# ---------------------------------------------------
# Tariff configuration
# ---------------------------------------------------
TARIFF = {
    "Standard": 500,
    "Deluxe": 1000,
    "Suite": 2000
}


# ---------------------------------------------------
# Guest Info
# ---------------------------------------------------
st.subheader("Guest Information")

col1, col2 = st.columns(2)

with col1:
    guest_name = st.text_input("Guest Name")
    phone = st.text_input("Phone Number")
    location = st.text_input("Location")

with col2:
    room_type = st.selectbox("Room Type", list(TARIFF.keys()))


# ---------------------------------------------------
# Stay Duration
# ---------------------------------------------------
st.subheader("Stay Details")

col3, col4 = st.columns(2)

with col3:
    check_in = st.datetime_input("Check-in Date & Time")

with col4:
    check_out = st.datetime_input("Check-out Date & Time")


# ---------------------------------------------------
# Payment Info
# ---------------------------------------------------
st.subheader("Payment Details")

gst_percent = st.number_input("GST %", min_value=0.0, value=18.0)
advance_paid = st.number_input("Advance Paid", min_value=0.0)


# ---------------------------------------------------
# Generate
# ---------------------------------------------------

if st.button("Generate Invoice"):

    if check_out <= check_in:
        st.error("Checkout must be after checkin.")
        st.stop()

    # Hours stayed
    total_hours = (check_out - check_in).total_seconds() / 3600

    # Convert to billable days
    days = math.ceil(total_hours / 24)

    tariff_per_day = TARIFF[room_type]

    room_total = days * tariff_per_day

    tax = room_total * (gst_percent / 100)
    grand_total = room_total + tax
    balance = grand_total - advance_paid

    # ---------------------------------------------------
    # Display Invoice
    # ---------------------------------------------------

    st.subheader("💰 Invoice")

    invoice = f"""
=============================
        HOTEL INVOICE
=============================
Guest Name : {guest_name}
Phone      : {phone}
Location   : {location}

Room Type  : {room_type}
Tariff/Day : ₹{tariff_per_day}

Check-in   : {check_in}
Check-out  : {check_out}

Hours Stayed : {round(total_hours, 2)}
Billable Days: {days}

Room Total : ₹{room_total}
GST ({gst_percent}%) : ₹{round(tax, 2)}
--------------------------------
Total      : ₹{round(grand_total, 2)}

Advance    : ₹{advance_paid}
--------------------------------
Balance    : ₹{round(balance, 2)}
=============================
"""

    st.text(invoice)
