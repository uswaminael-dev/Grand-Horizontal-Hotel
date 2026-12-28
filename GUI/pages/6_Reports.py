

import streamlit as st
import pandas as pd
import plotly.express as px

from auth import require_login
require_login()

if st.session_state.role != "Manager":
    st.error("Access denied. Manager only.")
    st.stop()

from db_connection import get_database


st.set_page_config(
    page_title="Reports & Analytics | Grand Horizon",
    page_icon="📊",
    layout="wide"
)

from theme import apply_theme

apply_theme()

st.title("Reports & Analytics")
st.write("Explore hotel operations through database reports.")
st.divider()

db = get_database()

if db is None:
    st.error("MongoDB connection failed.")
    st.stop()


# ---------------- COLLECTIONS ----------------

reservations = db["reservations"]
payments = db["payments"]
rooms = db["rooms"]
service_requests = db["serviceRequests"]


# ---------------- FETCH DATA ----------------

reservation_data = list(reservations.find({}, {"_id": 0}))
payment_data = list(payments.find({}, {"_id": 0}))
room_data = list(rooms.find({}, {"_id": 0}))
request_data = list(service_requests.find({}, {"_id": 0}))


# ---------------- SUMMARY METRICS ----------------

total_reservations = len(reservation_data)
total_payments = len(payment_data)
total_rooms = len(room_data)
total_requests = len(request_data)

recorded_payment_total = sum(
    float(p.get("amount", 0) or 0)
    for p in payment_data
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Reservations", total_reservations)
col2.metric("Payment Records", total_payments)
col3.metric("Total Rooms", total_rooms)
col4.metric("Service Requests", total_requests)

st.divider()

st.subheader("Recorded Payment Overview")

st.metric(
    "Total Recorded Payments",
    f"Rs. {recorded_payment_total:,.2f}"
)

st.caption(
    "This amount includes all payment records, regardless of payment status."
)

st.divider()


# ==================================================
# RESERVATION REPORTS
# ==================================================

st.subheader("Reservation Analytics")

if reservation_data:

    reservation_df = pd.DataFrame(reservation_data)

    if "reservationStatus" in reservation_df.columns:

        status_summary = (
            reservation_df["reservationStatus"]
            .value_counts()
            .reset_index()
        )

        status_summary.columns = ["Status", "Reservations"]

        fig = px.pie(
            status_summary,
            names="Status",
            values="Reservations",
            title="Reservations by Status",
            hole=0.45
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            status_summary,
            use_container_width=True,
            hide_index=True
        )

    if "bookingDate" in reservation_df.columns:

        reservation_df["bookingDate"] = pd.to_datetime(
            reservation_df["bookingDate"],
            errors="coerce"
        )

        monthly_bookings = (
            reservation_df
            .dropna(subset=["bookingDate"])
            .assign(
                Month=lambda df: df["bookingDate"].dt.to_period("M").astype(str)
            )
            .groupby("Month")
            .size()
            .reset_index(name="Reservations")
            .sort_values("Month")
        )

        if not monthly_bookings.empty:

            fig = px.bar(
                monthly_bookings,
                x="Month",
                y="Reservations",
                title="Monthly Booking Trend",
                text="Reservations"
            )

            st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No reservation data available.")


st.divider()


# ==================================================
# PAYMENT REPORTS
# ==================================================

st.subheader("Payment Analytics")

if payment_data:

    payment_df = pd.DataFrame(payment_data)

    if "paymentMethod" in payment_df.columns:

        method_summary = (
            payment_df
            .groupby("paymentMethod", dropna=False)
            .agg(
                Total_Transactions=("paymentId", "count"),
                Total_Amount=("amount", "sum")
            )
            .reset_index()
        )

        method_summary.columns = [
            "Payment Method",
            "Transactions",
            "Total Amount"
        ]

        fig = px.bar(
            method_summary,
            x="Payment Method",
            y="Total Amount",
            title="Payments by Payment Method",
            text_auto=".2s"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            method_summary,
            use_container_width=True,
            hide_index=True
        )

    if "paymentStatus" in payment_df.columns:

        payment_status = (
            payment_df["paymentStatus"]
            .value_counts()
            .reset_index()
        )

        payment_status.columns = ["Payment Status", "Transactions"]

        fig = px.pie(
            payment_status,
            names="Payment Status",
            values="Transactions",
            title="Payment Status Distribution",
            hole=0.45
        )

        st.plotly_chart(fig, use_container_width=True)

    if "paymentDate" in payment_df.columns:

        payment_df["paymentDate"] = pd.to_datetime(
            payment_df["paymentDate"],
            errors="coerce"
        )

        monthly_payments = (
            payment_df
            .dropna(subset=["paymentDate"])
            .assign(
                Month=lambda df: df["paymentDate"].dt.to_period("M").astype(str)
            )
            .groupby("Month")["amount"]
            .sum()
            .reset_index()
            .sort_values("Month")
        )

        if not monthly_payments.empty:

            fig = px.line(
                monthly_payments,
                x="Month",
                y="amount",
                markers=True,
                title="Monthly Recorded Payment Trend"
            )

            st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No payment data available.")


st.divider()


# ==================================================
# ROOM REPORT
# ==================================================

st.subheader("Room Status Overview")

if room_data:

    room_df = pd.DataFrame(room_data)

    if "roomStatus" in room_df.columns:

        room_summary = (
            room_df["roomStatus"]
            .value_counts()
            .reset_index()
        )

        room_summary.columns = ["Room Status", "Total Rooms"]

        fig = px.bar(
            room_summary,
            x="Room Status",
            y="Total Rooms",
            title="Rooms by Status",
            text="Total Rooms"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            room_summary,
            use_container_width=True,
            hide_index=True
        )

else:
    st.info("No room data available.")


st.divider()


# ==================================================
# SERVICE REQUEST REPORT
# ==================================================

st.subheader("Service Request Analytics")

if request_data:

    request_df = pd.DataFrame(request_data)

    if "requestStatus" in request_df.columns:

        request_summary = (
            request_df["requestStatus"]
            .value_counts()
            .reset_index()
        )

        request_summary.columns = ["Request Status", "Total Requests"]

        fig = px.pie(
            request_summary,
            names="Request Status",
            values="Total Requests",
            title="Service Requests by Status",
            hole=0.45
        )

        st.plotly_chart(fig, use_container_width=True)

        st.dataframe(
            request_summary,
            use_container_width=True,
            hide_index=True
        )

else:
    st.info("No service request data available.")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Grand Horizon Hotel · Reports & Analytics"
)