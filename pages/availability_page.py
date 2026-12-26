import streamlit as st

from database import SessionLocal

from services.availability_service import (
    update_availability,
    list_availability
)


DAYS = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]


def show_availability_page():

    st.title("⏰ Study Availability")

    st.write(
        "Set how many hours you can study each day."
    )

    user_id = st.session_state.get("user_id")

    if not user_id:
        st.error("You must be logged in.")
        return

    db = SessionLocal()

    try:

        existing = list_availability(
            db,
            user_id
        )

        existing_hours = {
            item.day_of_week: item.available_hours
            for item in existing
        }

        st.subheader("📅 Daily Study Hours")

        hours = {}

        for day_number, day_name in enumerate(DAYS):

            hours[day_number] = st.number_input(
                f"{day_name} (hours)",
                min_value=0.0,
                max_value=24.0,
                value=float(
                    existing_hours.get(
                        day_number,
                        2.0
                    )
                ),
                step=0.5,
                key=f"availability_{day_number}"
            )

        if st.button(
            "💾 Save Availability",
            use_container_width=True
        ):

            for day_number in range(7):

                update_availability(
                    db,
                    user_id,
                    day_number,
                    hours[day_number]
                )

            st.success(
                "Study availability saved successfully!"
            )

            st.rerun()

        st.divider()

        st.subheader("📊 Your Weekly Capacity")

        total_hours = sum(
            hours.values()
        )

        st.metric(
            "Available Study Hours Per Week",
            f"{total_hours:.1f} hours"
        )

    finally:

        db.close()