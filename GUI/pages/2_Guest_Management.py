
import re
import streamlit as st
import pandas as pd

from db_connection import get_database


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Guest Management | Grand Horizon",
    page_icon="👥",
    layout="wide"
)

from auth import require_login
require_login()

from theme import apply_theme

apply_theme()

st.title("Guest Management")
st.write("Manage hotel guest records from one place.")
st.divider()


# ---------------- DATABASE CONNECTION ----------------

db = get_database()

if db is None:
    st.error("MongoDB connection failed. Please start MongoDB Server.")
    st.stop()

guests_collection = db["guests"]


# ---------------- HELPER FUNCTIONS ----------------

def get_next_guest_id():
    """Generate the next available guest ID."""
    last_guest = guests_collection.find_one(
        {},
        sort=[("guestId", -1)]
    )

    if last_guest and isinstance(last_guest.get("guestId"), int):
        return last_guest["guestId"] + 1

    return 101


def get_guest_data():
    """Fetch guest records and remove MongoDB internal ID."""
    records = list(
        guests_collection.find(
            {},
            {"_id": 0}
        ).sort("guestId", 1)
    )

    return records


def show_guest_table(records):
    """Display guest records in a table."""
    if records:
        df = pd.DataFrame(records)

        preferred_order = [
            "guestId",
            "firstName",
            "lastName",
            "email",
            "phone",
            "nationalId",
            "city"
        ]

        columns = [
            col for col in preferred_order if col in df.columns
        ]

        st.dataframe(
            df[columns],
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No guest records found.")


# ---------------- SUMMARY METRICS ----------------

all_guests = get_guest_data()

col1, col2, col3 = st.columns(3)

col1.metric("Total Guests", len(all_guests))
col2.metric("Next Guest ID", get_next_guest_id())

cities_count = guests_collection.distinct("city")
col3.metric("Cities Represented", len(cities_count))

st.divider()


# ---------------- MODULE TABS ----------------

tab1, tab2, tab3, tab4 = st.tabs([
    "➕ Add Guest",
    "👥 View & Search",
    "✏️ Update Guest",
    "🗑️ Delete Guest"
])


# ==================================================
# TAB 1: ADD GUEST
# ==================================================

with tab1:

    st.subheader("Add New Guest")
    st.caption("Enter the guest's information below.")

    with st.form("add_guest_form", clear_on_submit=True):

        next_id = get_next_guest_id()

        st.info(f"Automatically assigned Guest ID: {next_id}")

        col1, col2 = st.columns(2)

        with col1:
            first_name = st.text_input("First Name *")
            email = st.text_input("Email Address *")
            national_id = st.text_input("National ID *")

        with col2:
            last_name = st.text_input("Last Name *")
            phone = st.text_input("Phone Number *")
            city = st.text_input("City *")

        add_button = st.form_submit_button(
            "Add Guest",
            use_container_width=True
        )

        if add_button:

            if not all([
                first_name.strip(),
                last_name.strip(),
                email.strip(),
                national_id.strip(),
                phone.strip(),
                city.strip()
            ]):
                st.error("Please fill in all required fields.")

            elif not re.fullmatch(
                r"[^@\s]+@[^@\s]+\.[^@\s]+",
                email.strip()
            ):
                st.error("Please enter a valid email address.")

            else:

                new_guest = {
                    "guestId": next_id,
                    "firstName": first_name.strip(),
                    "lastName": last_name.strip(),
                    "email": email.strip(),
                    "phone": phone.strip(),
                    "nationalId": national_id.strip(),
                    "city": city.strip()
                }

                try:
                    guests_collection.insert_one(new_guest)
                    st.success(
                        f"Guest added successfully! Guest ID: {next_id}"
                    )
                    st.rerun()

                except Exception as error:
                    st.error(f"Unable to add guest: {error}")


# ==================================================
# TAB 2: VIEW AND SEARCH GUESTS
# ==================================================

with tab2:

    st.subheader("Guest Records")

    search_text = st.text_input(
        "Search guests",
        placeholder="Enter guest ID, name, email or city..."
    )

    if search_text.strip():

        term = search_text.strip()

        search_conditions = [
            {"firstName": {"$regex": re.escape(term), "$options": "i"}},
            {"lastName": {"$regex": re.escape(term), "$options": "i"}},
            {"email": {"$regex": re.escape(term), "$options": "i"}},
            {"city": {"$regex": re.escape(term), "$options": "i"}},
            {"phone": {"$regex": re.escape(term), "$options": "i"}},
            {"nationalId": {"$regex": re.escape(term), "$options": "i"}}
        ]

        if term.isdigit():
            search_conditions.append({"guestId": int(term)})

        search_results = list(
            guests_collection.find(
                {"$or": search_conditions},
                {"_id": 0}
            ).sort("guestId", 1)
        )

        st.write(f"Search results: {len(search_results)}")
        show_guest_table(search_results)

    else:
        st.write(f"Showing all {len(all_guests)} guest records.")
        show_guest_table(all_guests)

    if st.button("Refresh Guest Records"):
        st.rerun()


# ==================================================
# TAB 3: UPDATE GUEST
# ==================================================

with tab3:

    st.subheader("Update Guest Information")

    guest_ids = sorted(
        [
            record["guestId"]
            for record in all_guests
            if "guestId" in record
        ]
    )

    if guest_ids:

        selected_id = st.selectbox(
            "Select Guest ID",
            guest_ids,
            key="update_guest_id"
        )

        selected_guest = guests_collection.find_one(
            {"guestId": selected_id}
        )

        if selected_guest:

            with st.form("update_guest_form"):

                col1, col2 = st.columns(2)

                with col1:
                    updated_first_name = st.text_input(
                        "First Name",
                        value=selected_guest.get("firstName", "")
                    )

                    updated_email = st.text_input(
                        "Email Address",
                        value=selected_guest.get("email", "")
                    )

                    updated_national_id = st.text_input(
                        "National ID",
                        value=selected_guest.get("nationalId", "")
                    )

                with col2:
                    updated_last_name = st.text_input(
                        "Last Name",
                        value=selected_guest.get("lastName", "")
                    )

                    updated_phone = st.text_input(
                        "Phone Number",
                        value=selected_guest.get("phone", "")
                    )

                    updated_city = st.text_input(
                        "City",
                        value=selected_guest.get("city", "")
                    )

                update_button = st.form_submit_button(
                    "Save Changes",
                    use_container_width=True
                )

                if update_button:

                    updated_values = [
                        updated_first_name,
                        updated_last_name,
                        updated_email,
                        updated_national_id,
                        updated_phone,
                        updated_city
                    ]

                    if not all(value.strip() for value in updated_values):
                        st.error("All fields are required.")

                    elif not re.fullmatch(
                        r"[^@\s]+@[^@\s]+\.[^@\s]+",
                        updated_email.strip()
                    ):
                        st.error("Please enter a valid email address.")

                    else:

                        update_data = {
                            "firstName": updated_first_name.strip(),
                            "lastName": updated_last_name.strip(),
                            "email": updated_email.strip(),
                            "nationalId": updated_national_id.strip(),
                            "phone": updated_phone.strip(),
                            "city": updated_city.strip()
                        }

                        try:
                            result = guests_collection.update_one(
                                {"guestId": selected_id},
                                {"$set": update_data}
                            )

                            if result.modified_count > 0:
                                st.success("Guest updated successfully!")
                                st.rerun()
                            else:
                                st.info("No changes were made.")

                        except Exception as error:
                            st.error(f"Unable to update guest: {error}")

    else:
        st.info("No guest records available to update.")


# ==================================================
# TAB 4: DELETE GUEST
# ==================================================

with tab4:

    st.subheader("Delete Guest Record")

    if guest_ids:

        delete_id = st.selectbox(
            "Select Guest ID to Delete",
            guest_ids,
            key="delete_guest_id"
        )

        delete_guest = guests_collection.find_one(
            {"guestId": delete_id}
        )

        if delete_guest:

            guest_name = (
                f"{delete_guest.get('firstName', '')} "
                f"{delete_guest.get('lastName', '')}"
            )

            st.warning(
                f"You are about to delete Guest {delete_id}: {guest_name}"
            )

            confirm_delete = st.checkbox(
                "I confirm that I want to permanently delete this guest."
            )

            if st.button(
                "Delete Guest",
                type="primary",
                disabled=not confirm_delete
            ):

                try:
                    result = guests_collection.delete_one(
                        {"guestId": delete_id}
                    )

                    if result.deleted_count == 1:
                        st.success("Guest deleted successfully!")
                        st.rerun()
                    else:
                        st.error("Guest record was not found.")

                except Exception as error:
                    st.error(f"Unable to delete guest: {error}")

    else:
        st.info("No guest records available to delete.")


# ---------------- FOOTER ----------------

st.divider()

st.caption("Grand Horizon Hotel · Guest Management Module")