

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from pathlib import Path

from db_connection import get_database


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Dashboard | Grand Horizon",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)

from auth import require_login
require_login()

from theme import apply_theme

apply_theme()

# =====================================================
# LOAD EXTERNAL CSS
# =====================================================

CSS_PATH = Path(__file__).resolve().parents[1] / "assets" / "style.css"

if CSS_PATH.exists():
    with open(CSS_PATH, "r", encoding="utf-8") as css_file:
        st.markdown(
            f"<style>{css_file.read()}</style>",
            unsafe_allow_html=True
        )


# =====================================================
# PLOTLY COLOR THEME
# =====================================================

TEAL = "#245568"
OCEAN = "#3A7182"
LIGHT_TEAL = "#75A6B2"
PALE_TEAL = "#A9C8CE"
GOLD = "#D7AE43"
SLATE = "#71818A"
LAVENDER = "#9A83A8"

px.defaults.color_discrete_sequence = [
    TEAL,
    OCEAN,
    LIGHT_TEAL,
    PALE_TEAL,
    GOLD,
    SLATE,
    LAVENDER
]


def apply_chart_theme(fig):

    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Inter",
            color="#263B45",
            size=12
        ),
        title_font=dict(
            family="Manrope",
            color=TEAL,
            size=17
        ),
        legend=dict(
            font=dict(color="#263B45")
        ),
        margin=dict(
            t=55,
            b=25,
            l=20,
            r=20
        ),
        hoverlabel=dict(
            bgcolor="#245568",
            font_color="#FFFFFF"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#EAF0F2",
        zeroline=False
    )

    return fig


# =====================================================
# DATABASE CONNECTION
# =====================================================

db = get_database()

if db is None:
    st.error("MongoDB connection failed. Please start MongoDB Server.")
    st.stop()


# Collections
guests_collection = db["guests"]
reservations_collection = db["reservations"]
rooms_collection = db["rooms"]
payments_collection = db["payments"]
requests_collection = db["serviceRequests"]


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def format_currency(value):

    try:
        return f"Rs. {float(value):,.0f}"
    except (ValueError, TypeError):
        return "Rs. 0"


def get_status_summary(collection, field):

    pipeline = [
        {
            "$group": {
                "_id": {
                    "$ifNull": [f"${field}", "Unknown"]
                },
                "total": {"$sum": 1}
            }
        },
        {
            "$sort": {"total": -1}
        }
    ]

    return list(collection.aggregate(pipeline))


def prepare_status_dataframe(data, label_name, value_name):

    if not data:
        return pd.DataFrame(columns=[label_name, value_name])

    df = pd.DataFrame(data)

    df.columns = [label_name, value_name]

    return df


def metric_card(icon, label, value):

    st.markdown(f"""
    <div class="dashboard-metric">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def section_title(title, subtitle=None):

    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.caption(subtitle)


# =====================================================
# HEADER
# =====================================================

header_left, header_right = st.columns([5, 1])

with header_left:

    current_date = datetime.now().strftime("%A, %d %B %Y")

    st.markdown(f"""
    <div class="dashboard-hero">
        <div class="hero-small">GRAND HORIZON HOTEL</div>
        <div class="hero-title">Welcome to Your Dashboard</div>
        <div class="hero-description">
            Manage your hotel operations from one central place.
        </div>
        <div class="hero-date">📅 {current_date}</div>
    </div>
    """, unsafe_allow_html=True)

with header_right:

    st.write("")

    if st.button("↻ Refresh", use_container_width=True):
        st.rerun()


# =====================================================
# LIVE DATABASE METRICS
# =====================================================

total_guests = guests_collection.count_documents({})
total_reservations = reservations_collection.count_documents({})
total_rooms = rooms_collection.count_documents({})
total_requests = requests_collection.count_documents({})
total_payments = payments_collection.count_documents({})

total_collections = len(db.list_collection_names())

total_documents = sum([
    total_guests,
    total_reservations,
    total_rooms,
    total_requests,
    total_payments,
    db["employees"].count_documents({}),
    db["roomTypes"].count_documents({}),
    db["hotelServices"].count_documents({}),
    db["departments"].count_documents({}),
    db["housekeepingTasks"].count_documents({}),
    db["reviews"].count_documents({})
])


# =====================================================
# PAYMENT TOTAL
# =====================================================

payment_pipeline = [
    {
        "$group": {
            "_id": None,
            "totalAmount": {"$sum": "$amount"}
        }
    }
]

payment_result = list(
    payments_collection.aggregate(payment_pipeline)
)

recorded_payment_amount = (
    payment_result[0].get("totalAmount", 0)
    if payment_result else 0
)


# =====================================================
# ROOM STATUS COUNTS
# =====================================================

room_status_data = get_status_summary(
    rooms_collection,
    "roomStatus"
)

room_status_df = prepare_status_dataframe(
    room_status_data,
    "Room Status",
    "Total Rooms"
)

# Normalize status labels only for calculating these two metrics.
normalized_room_status = {
    str(row["Room Status"]).strip().upper(): int(row["Total Rooms"])
    for _, row in room_status_df.iterrows()
}

available_rooms = normalized_room_status.get("AVAILABLE", 0)
occupied_rooms = normalized_room_status.get("OCCUPIED", 0)


# =====================================================
# TOP METRIC CARDS
# =====================================================

section_title(
    "Hotel at a Glance",
    "A live snapshot of your hotel management system."
)

metric_columns = st.columns(4)

metrics = [
    ("👥", "Total Guests", f"{total_guests:,}"),
    ("📅", "Reservations", f"{total_reservations:,}"),
    ("🛏️", "Total Rooms", f"{total_rooms:,}"),
    ("🛎️", "Service Requests", f"{total_requests:,}")
]

for column, item in zip(metric_columns, metrics):

    with column:
        metric_card(*item)


st.write("")


# =====================================================
# SECONDARY METRIC CARDS
# =====================================================

secondary_columns = st.columns(3)

secondary_metrics = [
    ("🟢", "Available Rooms", f"{available_rooms:,}"),
    ("🔵", "Occupied Rooms", f"{occupied_rooms:,}"),
    ("💳", "Recorded Payments", format_currency(recorded_payment_amount))
]

for column, item in zip(secondary_columns, secondary_metrics):

    with column:
        metric_card(*item)


st.caption(
    "Recorded payment amount includes all payment documents. "
    "It should not be interpreted as completed revenue."
)

st.write("")


# =====================================================
# DATABASE INFORMATION
# =====================================================

with st.expander("Database Information"):

    db_col1, db_col2 = st.columns(2)

    with db_col1:
        st.metric("Database Name", "GrandHorizonHotel")
        st.metric("Total Collections", total_collections)

    with db_col2:
        st.metric("Total Documents", f"{total_documents:,}")
        st.metric("Payment Records", f"{total_payments:,}")


st.divider()


# =====================================================
# HOTEL OPERATIONS OVERVIEW
# =====================================================

section_title(
    "Hotel Operations Overview",
    "Monitor room availability and reservation activity."
)

left_chart, right_chart = st.columns(2)


# -----------------------------------------------------
# ROOM STATUS CHART
# -----------------------------------------------------

with left_chart:

    st.subheader("Room Status Distribution")

    if not room_status_df.empty:

        fig = px.pie(
            room_status_df,
            names="Room Status",
            values="Total Rooms",
            hole=0.62
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(
                line=dict(
                    color="#FFFFFF",
                    width=3
                )
            )
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No room status information available.")


# -----------------------------------------------------
# RESERVATION STATUS CHART
# -----------------------------------------------------

with right_chart:

    st.subheader("Reservation Status")

    reservation_status_data = get_status_summary(
        reservations_collection,
        "reservationStatus"
    )

    reservation_df = prepare_status_dataframe(
        reservation_status_data,
        "Reservation Status",
        "Total Reservations"
    )

    if not reservation_df.empty:

        fig = px.bar(
            reservation_df,
            x="Reservation Status",
            y="Total Reservations",
            text="Total Reservations",
            color="Reservation Status"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No reservation information available.")


st.divider()


# =====================================================
# MONTHLY BOOKING TREND
# =====================================================

section_title(
    "Booking Performance",
    "Understand how reservations are distributed across months."
)

booking_records = list(
    reservations_collection.find(
        {},
        {
            "_id": 0,
            "bookingDate": 1,
            "reservationId": 1
        }
    )
)

if booking_records:

    booking_df = pd.DataFrame(booking_records)

    booking_df["bookingDate"] = pd.to_datetime(
        booking_df["bookingDate"],
        errors="coerce",
        utc=True
    )

    booking_df = booking_df.dropna(
        subset=["bookingDate"]
    )

    if not booking_df.empty:

        booking_df["Month"] = (
            booking_df["bookingDate"]
            .dt.strftime("%Y-%m")
        )

        monthly_data = (
            booking_df
            .groupby("Month")
            .size()
            .reset_index(name="Total Bookings")
            .sort_values("Month")
        )

        fig = px.area(
            monthly_data,
            x="Month",
            y="Total Bookings",
            markers=True
        )

        fig.update_traces(
            line=dict(
                color=TEAL,
                width=3
            ),
            fillcolor="rgba(58, 113, 130, 0.18)",
            marker=dict(
                color=OCEAN,
                size=8
            )
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No valid booking dates are available.")

else:
    st.info("No booking records available.")


st.divider()


# =====================================================
# PAYMENTS AND SERVICE REQUESTS
# =====================================================

section_title(
    "Payments & Guest Services",
    "View payment methods and guest service activity."
)

payment_column, request_column = st.columns(2)


# -----------------------------------------------------
# PAYMENT METHOD CHART
# -----------------------------------------------------

with payment_column:

    st.subheader("Payment Methods")

    payment_method_data = get_status_summary(
        payments_collection,
        "paymentMethod"
    )

    payment_method_df = prepare_status_dataframe(
        payment_method_data,
        "Payment Method",
        "Transactions"
    )

    if not payment_method_df.empty:

        fig = px.pie(
            payment_method_df,
            names="Payment Method",
            values="Transactions",
            hole=0.55
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No payment records available.")


# -----------------------------------------------------
# SERVICE REQUEST STATUS CHART
# -----------------------------------------------------

with request_column:

    st.subheader("Service Request Status")

    request_status_data = get_status_summary(
        requests_collection,
        "requestStatus"
    )

    request_df = prepare_status_dataframe(
        request_status_data,
        "Request Status",
        "Total Requests"
    )

    if not request_df.empty:

        fig = px.bar(
            request_df,
            x="Request Status",
            y="Total Requests",
            text="Total Requests",
            color="Request Status"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig = apply_chart_theme(fig)

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("No service request records available.")


st.divider()


# =====================================================
# RECENT RESERVATIONS
# =====================================================

section_title(
    "Recent Reservations",
    "A quick look at the latest hotel bookings."
)

# Fetch reservations once.
recent_reservations = list(
    reservations_collection.find(
        {},
        {
            "_id": 0,
            "reservationId": 1,
            "guestId": 1,
            "bookingDate": 1,
            "checkInDate": 1,
            "checkOutDate": 1,
            "reservationStatus": 1
        }
    ).sort("bookingDate", -1).limit(8)
)


if recent_reservations:

    # Fetch guest records in one query instead of one query per reservation.
    guest_ids = list({
        reservation.get("guestId")
        for reservation in recent_reservations
        if reservation.get("guestId") is not None
    })

    guest_records = list(
        guests_collection.find(
            {"guestId": {"$in": guest_ids}},
            {
                "_id": 0,
                "guestId": 1,
                "firstName": 1,
                "lastName": 1
            }
        )
    )

    guest_lookup = {
        guest["guestId"]: (
            f"{guest.get('firstName', '')} "
            f"{guest.get('lastName', '')}"
        ).strip()
        for guest in guest_records
    }

    recent_rows = []

    for reservation in recent_reservations:

        guest_name = guest_lookup.get(
            reservation.get("guestId"),
            "Unknown Guest"
        )

        recent_rows.append({
            "Reservation ID": reservation.get("reservationId", "N/A"),
            "Guest Name": guest_name,
            "Booking Date": str(reservation.get("bookingDate", "N/A"))[:10],
            "Check In": str(reservation.get("checkInDate", "N/A"))[:10],
            "Check Out": str(reservation.get("checkOutDate", "N/A"))[:10],
            "Status": reservation.get("reservationStatus", "Unknown")
        })

    recent_df = pd.DataFrame(recent_rows)

    st.dataframe(
        recent_df,
        use_container_width=True,
        hide_index=True
    )

else:
    st.info("No recent reservations found.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="dashboard-footer">
    <div class="footer-brand">GRAND HORIZON</div>
    <div>HOTEL MANAGEMENT SYSTEM</div>
    <br>
    Semester Project · Database Management System
    <br>
    Developed by Uswa Minael & Maheen Akbar
    <br>
    Roll No: FA25-BDS-050 · FA25-BDS-025
</div>
""", unsafe_allow_html=True)