
import streamlit as st


def require_login():

    if not st.session_state.get("logged_in", False):

        st.warning("Please login to access this page.")

        st.switch_page("app.py")


def show_sidebar():

    st.sidebar.title("📚 Rural Education AI")

    st.sidebar.write("Learning for Everyone")

    st.sidebar.markdown("---")

    st.sidebar.write(
        "👤 Welcome, " +
        st.session_state.get("student_name", "Student")
    )

    st.sidebar.markdown("---")

    st.sidebar.write("🌱 Learn • Practice • Grow")

    st.sidebar.markdown(
        """
        <style>
        [data-testid="stSidebar"] {
            position: relative;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.sidebar.markdown("---")

    if st.sidebar.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state.logged_in = False

        st.session_state.student_name = ""

        st.switch_page("app.py")
