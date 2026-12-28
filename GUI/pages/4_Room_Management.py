
import streamlit as st
import pandas as pd

from db_connection import get_database

st.set_page_config(
    page_title="Room Management | Grand Horizon",
    page_icon="🛏️",
    layout="wide"
)

from auth import require_login
require_login()

from theme import apply_theme

apply_theme()

st.title("Room Management")
st.write("Manage hotel rooms and their availability status.")
st.divider()

db = get_database()

if db is None:
    st.error("MongoDB connection failed.")
    st.stop()

rooms = db["rooms"]
room_types = db["roomTypes"]


def get_next_room_id():
    last = rooms.find_one({}, sort=[("roomId", -1)])
    return last["roomId"] + 1 if last else 1


def display_rooms(records):
    if records:
        data = []
        for room in records:
            data.append({
                "Room ID": room.get("roomId"),
                "Room Number": room.get("roomNumber"),
                "Room Type ID": room.get("roomTypeId"),
                "Floor": room.get("floorNumber"),
                "Status": room.get("roomStatus")
            })

        st.dataframe(
            pd.DataFrame(data),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No room records found.")


all_rooms = list(rooms.find().sort("roomId", 1))

col1, col2, col3 = st.columns(3)

col1.metric("Total Rooms", len(all_rooms))
col2.metric(
    "Available Rooms",
    rooms.count_documents({"roomStatus": "AVAILABLE"})
)
col3.metric(
    "Occupied Rooms",
    rooms.count_documents({"roomStatus": "OCCUPIED"})
)

st.divider()

tab1, tab2, tab3 = st.tabs([
    "View & Search",
    "Add Room",
    "Update Room Status"
])


# ---------------- VIEW AND SEARCH ----------------

with tab1:
    st.subheader("Room Records")

    search = st.text_input(
        "Search by Room Number or Room ID"
    )

    if search.strip().isdigit():
        number = int(search.strip())
        filtered = list(rooms.find({
            "$or": [
                {"roomId": number},
                {"roomNumber": number}
            ]
        }).sort("roomId", 1))
    elif search.strip():
        filtered = []
    else:
        filtered = all_rooms

    display_rooms(filtered)


# ---------------- ADD ROOM ----------------

with tab2:
    st.subheader("Add New Room")

    type_records = list(room_types.find().sort("roomTypeId", 1))

    if not type_records:
        st.warning("No room types found. Add room types first.")
    else:
        type_options = {
            f'{t.get("roomTypeId")} - {t.get("typeName", "Room Type")}':
            t.get("roomTypeId")
            for t in type_records
        }

        with st.form("add_room_form"):

            new_id = get_next_room_id()
            st.info(f"New Room ID: {new_id}")

            room_number = st.number_input(
                "Room Number",
                min_value=1,
                step=1
            )

            selected_type = st.selectbox(
                "Room Type",
                list(type_options.keys())
            )

            floor_number = st.number_input(
                "Floor Number",
                min_value=0,
                step=1
            )

            status_options = sorted(
                set(rooms.distinct("roomStatus"))
            )

            if not status_options:
                status_options = ["AVAILABLE"]

            room_status = st.selectbox(
                "Room Status",
                status_options
            )

            submitted = st.form_submit_button(
                "Add Room",
                use_container_width=True
            )

            if submitted:

                if rooms.find_one({"roomNumber": int(room_number)}):
                    st.error("This room number already exists.")

                else:
                    new_room = {
                        "roomId": new_id,
                        "roomNumber": int(room_number),
                        "roomTypeId": type_options[selected_type],
                        "floorNumber": int(floor_number),
                        "roomStatus": room_status
                    }

                    try:
                        rooms.insert_one(new_room)
                        st.success("Room added successfully!")
                        st.rerun()
                    except Exception as error:
                        st.error(f"Unable to add room: {error}")


# ---------------- UPDATE ROOM STATUS ----------------

with tab3:
    st.subheader("Update Room Status")

    if all_rooms:

        room_ids = [r["roomId"] for r in all_rooms]

        selected_id = st.selectbox(
            "Select Room ID",
            room_ids
        )

        selected_room = rooms.find_one(
            {"roomId": selected_id}
        )

        current_status = selected_room.get(
            "roomStatus", "AVAILABLE"
        )

        status_options = sorted(
            set(rooms.distinct("roomStatus") + [current_status])
        )

        new_status = st.selectbox(
            "New Room Status",
            status_options,
            index=status_options.index(current_status)
        )

        if st.button("Save Room Status"):

            try:
                rooms.update_one(
                    {"roomId": selected_id},
                    {"$set": {"roomStatus": new_status}}
                )

                st.success("Room status updated successfully!")
                st.rerun()

            except Exception as error:
                st.error(f"Unable to update room: {error}")

    else:
        st.info("No rooms available.")


st.divider()
st.caption("Grand Horizon Hotel · Room Management Module")