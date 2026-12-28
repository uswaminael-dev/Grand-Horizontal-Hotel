
import streamlit as st
import pandas as pd
from datetime import datetime, date
from db_connection import get_database

st.set_page_config(
    page_title="Reservations | Grand Horizon",
    page_icon="📅",
    layout="wide"
)

from auth import require_login
require_login()


from theme import apply_theme

apply_theme()

st.title("Reservation Management")
st.write("Manage hotel bookings and room assignments.")
st.divider()

db = get_database()

if db is None:
    st.error("MongoDB connection failed.")
    st.stop()

reservations = db["reservations"]
guests = db["guests"]
rooms = db["rooms"]


def next_reservation_id():
    last = reservations.find_one({}, sort=[("reservationId", -1)])
    return last["reservationId"] + 1 if last else 1


def show_reservations(records):
    if records:
        rows = []
        for r in records:
            rows.append({
                "Reservation ID": r.get("reservationId"),
                "Guest ID": r.get("guestId"),
                "Booking Date": r.get("bookingDate"),
                "Check In": r.get("checkInDate"),
                "Check Out": r.get("checkOutDate"),
                "Status": r.get("reservationStatus"),
                "Guests": r.get("numberOfGuests"),
                "Room Assignments": len(r.get("roomAssignments", []))
            })
        st.dataframe(pd.DataFrame(rows), use_container_width=True,
                     hide_index=True)
    else:
        st.info("No reservations found.")


all_records = list(reservations.find().sort("reservationId", 1))

c1, c2, c3 = st.columns(3)
c1.metric("Total Reservations", len(all_records))
c2.metric("Confirmed Reservations", reservations.count_documents(
    {"reservationStatus": "CONFIRMED"}
))
c3.metric("Pending Reservations", reservations.count_documents(
    {"reservationStatus": "PENDING"}
))

st.divider()

tab1, tab2, tab3 = st.tabs([
    "View & Search", "Add Reservation", "Update Status"
])

with tab1:
    st.subheader("All Reservations")
    term = st.text_input(
        "Search by Reservation ID or Guest ID",
        key="reservation_search"
    )

    if term.strip().isdigit():
        number = int(term.strip())
        filtered = list(reservations.find({
            "$or": [
                {"reservationId": number},
                {"guestId": number}
            ]
        }).sort("reservationId", 1))
    elif term.strip():
        filtered = []
    else:
        filtered = all_records

    show_reservations(filtered)

with tab2:
    st.subheader("Create New Reservation")

    guest_records = list(guests.find().sort("guestId", 1))
    room_records = list(rooms.find().sort("roomId", 1))

    if not guest_records:
        st.warning("Add guests before creating reservations.")
    elif not room_records:
        st.warning("No rooms are available in the database.")
    else:
        guest_options = {
            f'{g.get("guestId")} - {g.get("firstName", "")} {g.get("lastName", "")}':
            g.get("guestId")
            for g in guest_records
        }

        room_options = {
            f'{r.get("roomId")} - Room {r.get("roomNumber", "")} ({r.get("roomStatus", "")})':
            r.get("roomId")
            for r in room_records
        }

        with st.form("new_reservation_form"):
            st.info(f"New Reservation ID: {next_reservation_id()}")

            guest_label = st.selectbox(
                "Select Guest", list(guest_options.keys())
            )

            selected_rooms = st.multiselect(
                "Select Room(s)", list(room_options.keys())
            )

            col1, col2 = st.columns(2)
            with col1:
                check_in = st.date_input("Check-in Date", value=date.today())
                booking_date = st.date_input(
                    "Booking Date", value=date.today()
                )
            with col2:
                check_out = st.date_input("Check-out Date", value=date.today())
                number_of_guests = st.number_input(
                    "Number of Guests", min_value=1, max_value=20, value=1
                )

            nightly_rate = st.number_input(
                "Nightly Rate per Selected Room",
                min_value=0.0,
                value=5000.0,
                step=500.0
            )

            submitted = st.form_submit_button(
                "Create Reservation", use_container_width=True
            )

            if submitted:
                if check_out <= check_in:
                    st.error("Check-out must be after check-in.")
                elif not selected_rooms:
                    st.error("Please select at least one room.")
                else:
                    assignments = [
                        {
                            "roomId": room_options[label],
                            "nightlyRate": nightly_rate
                        }
                        for label in selected_rooms
                    ]

                    new_record = {
                        "reservationId": next_reservation_id(),
                        "guestId": guest_options[guest_label],
                        "bookingDate": datetime.combine(
                            booking_date, datetime.min.time()
                        ),
                        "checkInDate": datetime.combine(
                            check_in, datetime.min.time()
                        ),
                        "checkOutDate": datetime.combine(
                            check_out, datetime.min.time()
                        ),
                        "reservationStatus": "PENDING",
                        "numberOfGuests": int(number_of_guests),
                        "roomAssignments": assignments
                    }

                    try:
                        reservations.insert_one(new_record)
                        st.success("Reservation created successfully!")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Could not create reservation: {error}")

with tab3:
    st.subheader("Update Reservation Status")

    if all_records:
        ids = [r["reservationId"] for r in all_records]
        selected_id = st.selectbox("Reservation ID", ids)

        current = reservations.find_one(
            {"reservationId": selected_id}
        )
        current_status = current.get("reservationStatus", "PENDING")

        statuses = sorted(set(
            reservations.distinct("reservationStatus")
            + [current_status]
        ))

        new_status = st.selectbox(
            "New Status",
            statuses,
            index=statuses.index(current_status)
        )

        if st.button("Update Reservation"):
            reservations.update_one(
                {"reservationId": selected_id},
                {"$set": {"reservationStatus": new_status}}
            )
            st.success("Reservation status updated.")
            st.rerun()
    else:
        st.info("No reservations available.")

st.divider()
st.caption("Grand Horizon Hotel · Reservations Module")