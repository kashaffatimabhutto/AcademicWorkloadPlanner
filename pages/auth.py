import streamlit as st

from database import SessionLocal
from services.user_service import register_user, login_user
from services.auth_service import create_access_token


def show_auth_page():
    st.title("🎓 Academic Workload Planner")

    st.write("Please login or create a new account.")

    tab1, tab2 = st.tabs(["🔐 Login", "📝 Register"])

    # ---------------- LOGIN ----------------
    with tab1:
        st.subheader("Login")

        login_username = st.text_input(
            "Username",
            key="login_username"
        )

        login_password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", use_container_width=True):
            if not login_username or not login_password:
                st.error("Please enter username and password.")
            else:
                db = SessionLocal()

                try:
                    user, message = login_user(
                        db,
                        login_username,
                        login_password
                    )

                    if user:
                        token = create_access_token(user.id)

                        st.session_state["logged_in"] = True
                        st.session_state["user_id"] = user.id
                        st.session_state["username"] = user.username
                        st.session_state["access_token"] = token

                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error(message)

                finally:
                    db.close()

    # ---------------- REGISTER ----------------
    with tab2:
        st.subheader("Create Account")

        register_username = st.text_input(
            "Choose Username",
            key="register_username"
        )

        register_password = st.text_input(
            "Choose Password",
            type="password",
            key="register_password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            key="confirm_password"
        )

        if st.button("Create Account", use_container_width=True):

            if register_password != confirm_password:
                st.error("Passwords do not match.")

            else:
                db = SessionLocal()

                try:
                    user, message = register_user(
                        db,
                        register_username,
                        register_password
                    )

                    if user:
                        st.success(
                            "Account created successfully! "
                            "You can now login."
                        )
                    else:
                        st.error(message)

                finally:
                    db.close()