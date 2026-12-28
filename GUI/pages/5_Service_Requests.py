
import streamlit as st
import pandas as pd
from datetime import datetime, date

from db_connection import get_database


st.set_page_config(
    page_title="Service Requests | Grand Horizon",
    page_icon="🛎️",
    layout="wide"
)

from auth import require_login
require_login()

from theme import apply_theme

apply_theme()

st.title("Service Request Management")
st.write("Manage guest service requests and their statuses.")
st.divider()

db = get_database()

if db is None:
    st.error("MongoDB connection failed.")
    st.stop()

requests_collection = db["serviceRequests"]
guests_collection = db["guests"]
services_collection = db["hotelServices"]


# ---------------- HELPER FUNCTIONS ----------------

def get_next_request_id():
    last = requests_collection.find_one(
        {},
        sort=[("requestId", -1)]
    )
    return last["requestId"] + 1 if last else 1


def get_request_records():
    return list(
        requests_collection.find(
            {},
            {"_id": 0}
        ).sort("requestId", 1)
    )


def display_requests(records):
    if not records:
        st.info("No service requests found.")
        return

    rows = []

    for request in records:
        guest = guests_collection.find_one(
            {"guestId": request.get("guestId")},
            {"_id": 0, "firstName": 1, "lastName": 1}
        )

        service = services_collection.find_one(
            {"serviceId": request.get("serviceId")},
            {"_id": 0, "serviceName": 1}
        )

        guest_name = "Unknown Guest"
        if guest:
            guest_name = (
                f"{guest.get('firstName', '')} "
                f"{guest.get('lastName', '')}"
            ).strip()

        rows.append({
            "Request ID": request.get("requestId"),
            "Guest ID": request.get("guestId"),
            "Guest Name": guest_name,
            "Service": service.get("serviceName", "Unknown")
                if service else "Unknown",
            "Request Date": request.get("requestDate"),
            "Quantity": request.get("quantity"),
            "Status": request.get("requestStatus")
        })

    st.dataframe(
        pd.DataFrame(rows),
        use_container_width=True,
        hide_index=True
    )


# ---------------- SUMMARY ----------------

all_requests = get_request_records()

total_requests = len(all_requests)

col1, col2, col3 = st.columns(3)

col1.metric("Total Requests", total_requests)

pending_count = requests_collection.count_documents({
    "requestStatus": "PENDING"
})

completed_count = requests_collection.count_documents({
    "requestStatus": "COMPLETED"
})

col2.metric("Pending Requests", pending_count)
col3.metric("Completed Requests", completed_count)

st.divider()


# ---------------- TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "View & Search",
    "Add Request",
    "Update Status"
])


# ==================================================
# TAB 1: VIEW AND SEARCH
# ==================================================

with tab1:

    st.subheader("All Service Requests")

    search = st.text_input(
        "Search by Request ID or Guest ID",
        placeholder="Enter an ID..."
    )

    if search.strip().isdigit():

        number = int(search.strip())

        filtered = list(
            requests_collection.find({
                "$or": [
                    {"requestId": number},
                    {"guestId": number}
                ]
            }, {"_id": 0}).sort("requestId", 1)
        )

    elif search.strip():
        filtered = []

    else:
        filtered = all_requests

    st.caption(f"Showing {len(filtered)} request(s).")
    display_requests(filtered)


# ==================================================
# TAB 2: ADD REQUEST
# ==================================================

with tab2:

    st.subheader("Create New Service Request")

    guest_records = list(
        guests_collection.find().sort("guestId", 1)
    )

    service_records = list(
        services_collection.find().sort("serviceId", 1)
    )

    if not guest_records:
        st.warning("No guests found. Add a guest first.")

    elif not service_records:
        st.warning("No hotel services found.")

    else:

        guest_options = {
            f'{g.get("guestId")} - {g.get("firstName", "")} {g.get("lastName", "")}':
            g.get("guestId")
            for g in guest_records
        }

        service_options = {
            f'{s.get("serviceId")} - {s.get("serviceName", "Service")}':
            s.get("serviceId")
            for s in service_records
        }

        with st.form("add_service_request_form"):

            new_id = get_next_request_id()

            st.info(f"New Request ID: {new_id}")

            guest_label = st.selectbox(
                "Select Guest",
                list(guest_options.keys())
            )

            service_label = st.selectbox(
                "Select Hotel Service",
                list(service_options.keys())
            )

            request_date = st.date_input(
                "Request Date",
                value=date.today()
            )

            quantity = st.number_input(
                "Quantity",
                min_value=1,
                max_value=100,
                value=1
            )

            existing_statuses = sorted(
                set(requests_collection.distinct("requestStatus"))
            )

            initial_status = (
                "PENDING"
                if "PENDING" in existing_statuses
                else "PENDING"
            )

            submitted = st.form_submit_button(
                "Create Service Request",
                use_container_width=True
            )

            if submitted:

                new_request = {
                    "requestId": new_id,
                    "guestId": guest_options[guest_label],
                    "serviceId": service_options[service_label],
                    "requestDate": datetime.combine(
                        request_date,
                        datetime.min.time()
                    ),
                    "quantity": int(quantity),
                    "requestStatus": initial_status
                }

                try:
                    requests_collection.insert_one(new_request)

                    st.success(
                        f"Service request #{new_id} created successfully!"
                    )

                    st.rerun()

                except Exception as error:
                    st.error(f"Unable to create request: {error}")


# ==================================================
# TAB 3: UPDATE STATUS
# ==================================================

with tab3:

    st.subheader("Update Request Status")

    request_ids = [
        r["requestId"]
        for r in all_requests
        if "requestId" in r
    ]

    if request_ids:

        selected_id = st.selectbox(
            "Select Request ID",
            sorted(request_ids)
        )

        selected_request = requests_collection.find_one(
            {"requestId": selected_id}
        )

        current_status = selected_request.get(
            "requestStatus",
            "PENDING"
        )

        existing_statuses = requests_collection.distinct(
            "requestStatus"
        )

        standard_statuses = [
            "PENDING",
            "IN_PROGRESS",
            "COMPLETED",
            "CANCELLED"
        ]

        status_options = sorted(
            set(existing_statuses + standard_statuses)
        )

        new_status = st.selectbox(
            "New Status",
            status_options,
            index=status_options.index(current_status)
        )

        if st.button("Update Request Status"):

            try:
                result = requests_collection.update_one(
                    {"requestId": selected_id},
                    {"$set": {"requestStatus": new_status}}
                )

                if result.modified_count > 0:
                    st.success("Request status updated successfully!")
                    st.rerun()
                else:
                    st.info("No changes were made.")

            except Exception as error:
                st.error(f"Unable to update status: {error}")

    else:
        st.info("No service requests available.")


st.divider()
st.caption("Grand Horizon Hotel · Service Request Module")