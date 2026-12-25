import streamlit as st
import pandas as pd

from db_connection import (
    get_database,
    get_collection_count,
    get_total_documents
)


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Grand Horizon Hotel",
    page_icon="🏨",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CUSTOM CSS ----------------

def load_css():
    try:
        with open("assets/style.css", "r", encoding="utf-8") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("Style file not found. Default styling is active.")


load_css()


# ---------------- DATABASE CONNECTION ----------------

db = get_database()


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("# GRAND HORIZON")
    st.caption("HOTEL MANAGEMENT SYSTEM")

    st.divider()

    st.markdown("### Navigation")

    st.page_link("app.py", label="Dashboard", icon="🏠")
    st.page_link(
        "pages/2_Guest_Management.py",
        label="Guest Management",
        icon="👥"
    )
    st.page_link(
        "pages/3_Reservations.py",
        label="Reservations",
        icon="📅"
    )
    st.page_link(
        "pages/4_Room_Management.py",
        label="Room Management",
        icon="🛏️"
    )
    st.page_link(
        "pages/5_Service_Requests.py",
        label="Service Requests",
        icon="🛎️"
    )
    st.page_link(
        "pages/6_Reports.py",
        label="Reports & Analytics",
        icon="📊"
    )

    st.divider()

    st.caption("Semester Project · Database Management System")


# ---------------- DASHBOARD HEADER ----------------

st.title("Hotel Dashboard")
st.write(
    "Welcome to Grand Horizon Hotel Management System."
)

st.divider()


# ---------------- DATABASE STATUS ----------------

if db is not None:

    st.success("MongoDB Connected Successfully")

    collection_count = get_collection_count(db)
    total_documents = get_total_documents(db)

    # Live collection counts
    guests = db.guests.count_documents({})
    reservations = db.reservations.count_documents({})
    rooms = db.rooms.count_documents({})
    service_requests = db.serviceRequests.count_documents({})

    # ---------------- METRIC CARDS ----------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Collections", collection_count)
    col2.metric("Total Records", f"{total_documents:,}")
    col3.metric("Total Guests", guests)
    col4.metric("Reservations", reservations)

    st.divider()

    # ---------------- SECOND SECTION ----------------

    st.subheader("Hotel Overview")

    left, right = st.columns(2)

    with left:
        st.markdown("#### Room Management")

        st.metric("Total Rooms", rooms)

        room_status = list(
            db.rooms.aggregate([
                {
                    "$group": {
                        "_id": "$roomStatus",
                        "total": {"$sum": 1}
                    }
                },
                {"$sort": {"_id": 1}}
            ])
        )

        if room_status:
            room_df = pd.DataFrame(room_status)
            room_df.columns = ["Room Status", "Total Rooms"]
            st.dataframe(
                room_df,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No room data available.")

    with right:
        st.markdown("#### Service Requests")

        st.metric("Total Service Requests", service_requests)

        request_status = list(
            db.serviceRequests.aggregate([
                {
                    "$group": {
                        "_id": "$requestStatus",
                        "total": {"$sum": 1}
                    }
                },
                {"$sort": {"_id": 1}}
            ])
        )

        if request_status:
            request_df = pd.DataFrame(request_status)
            request_df.columns = ["Request Status", "Total Requests"]
            st.dataframe(
                request_df,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No service request data available.")

    st.divider()

    # ---------------- COLLECTION INFORMATION ----------------

    with st.expander("View Database Collections"):

        collections = sorted(db.list_collection_names())

        collection_data = []

        for name in collections:
            collection_data.append({
                "Collection Name": name,
                "Documents": db[name].count_documents({})
            })

        if collection_data:
            collection_df = pd.DataFrame(collection_data)

            st.dataframe(
                collection_df,
                use_container_width=True,
                hide_index=True
            )

else:
    st.error(
        "Unable to connect to MongoDB. "
        "Please make sure MongoDB Server is running."
    )


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <p>Semester Project · Database Management System</p>
        <p>Developed by Uswa Minael & Maheen Akbar</p>
        <p>Roll No: FA25-BDS-050 · FA25-BDS-025</p>
        <small>Grand Horizon Hotel Management System</small>
    </div>
    """,
    unsafe_allow_html=True
)