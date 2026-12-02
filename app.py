
import streamlit as st

from database import (
    create_database,
    register_student,
    login_student
)

# Page configuration
st.set_page_config(
    page_title="Rural Education AI",
    page_icon="📚",
    layout="wide"
)

# Create database
create_database()

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "student_name" not in st.session_state:
    st.session_state.student_name = ""


# If already logged in, open dashboard
if st.session_state.logged_in:

    st.switch_page("pages/Dashboard.py")


# Application heading
st.title("📚 Rural Education AI")

st.write(
    "Welcome to your digital learning platform."
)

st.markdown("---")

login_tab, register_tab = st.tabs(
    ["Login", "Register"]
)


# -------------------------------
# LOGIN
# -------------------------------

with login_tab:

    st.subheader("Student Login")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

    if login_button:

        student = login_student(
            username.strip(),
            password
        )

        if student:

            st.session_state.logged_in = True

            st.session_state.student_name = student

            st.success("Login successful!")

            st.switch_page("pages/Dashboard.py")

        else:

            st.error("Invalid username or password.")


# -------------------------------
# REGISTRATION
# -------------------------------

with register_tab:

    st.subheader("Create Student Account")

    with st.form("register_form"):

        full_name = st.text_input("Full Name")

        new_username = st.text_input("Create Username")

        new_password = st.text_input(
            "Create Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        register_button = st.form_submit_button("Register")

    if register_button:

        if not full_name.strip():

            st.warning("Please enter your full name.")

        elif not new_username.strip():

            st.warning("Please enter a username.")

        elif len(new_password) < 8:

            st.warning(
                "Password must contain at least 8 characters."
            )

        elif new_password != confirm_password:

            st.error("Passwords do not match.")

        else:

            success = register_student(
                full_name.strip(),
                new_username.strip(),
                new_password
            )

            if success:

                st.success(
                    "Registration successful! Please login."
                )

            else:

                st.error(
                    "Username already exists. Choose another."
                )
