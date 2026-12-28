import streamlit as st

USERS = {
    "manager": {
        "password": "Manager123",
        "role": "Manager"
    },
    "receptionist": {
        "password": "Reception123",
        "role": "Receptionist"
    }
}

def require_login():

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:

        st.title("Grand Horizon Hotel")
        st.subheader("Role-Based Login")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):

            user = USERS.get(username.lower())

            if user and user["password"] == password:

                st.session_state.logged_in = True
                st.session_state.role = user["role"]
                st.session_state.username = username
                st.rerun()

            else:
                st.error("Invalid username or password.")

        st.stop()

    st.sidebar.success(
        f"Logged in as: {st.session_state.role}"
    )

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.role = None
        st.session_state.username = None
        st.rerun()