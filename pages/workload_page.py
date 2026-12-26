import streamlit as st

from database import SessionLocal

from services.task_service import list_user_tasks
from services.availability_service import list_availability
from services.workload_service import (
    analyze_workload,
    get_overload_warnings
)


def show_workload_page():

    st.title("📊 Workload Analysis")

    st.write(
        "Analyze your academic workload "
        "and compare it with your available study hours."
    )

    user_id = st.session_state.get("user_id")

    if not user_id:
        st.error("You must be logged in.")
        return

    db = SessionLocal()

    try:

        # ---------------- GET DATA ----------------

        tasks = list_user_tasks(
            db,
            user_id
        )

        availability = list_availability(
            db,
            user_id
        )

        # ---------------- CHECK DATA ----------------

        if not tasks:

            st.info(
                "No tasks available for workload analysis."
            )

            return

        if not availability:

            st.warning(
                "Please set your study availability first."
            )

            return

        # ---------------- ANALYSIS ----------------

        analysis = analyze_workload(
            tasks,
            availability
        )

        warnings = get_overload_warnings(
            tasks,
            availability
        )

        # ---------------- SUMMARY ----------------

        st.subheader("📌 Workload Summary")

        total_workload = sum(
            item["workload_hours"]
            for item in analysis
        )

        total_available = sum(
            item["available_hours"]
            for item in analysis
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "📚 Total Workload",
                f"{total_workload:.1f} hours"
            )

        with col2:

            st.metric(
                "⏰ Available Hours",
                f"{total_available:.1f} hours"
            )

        with col3:

            st.metric(
                "⚠️ Overloaded Days",
                len(warnings)
            )

        st.divider()

        # ---------------- OVERLOAD WARNINGS ----------------

        st.subheader("⚠️ Overload Warnings")

        if warnings:

            for warning in warnings:

                st.error(
                    f"⚠️ {warning['date']} — "
                    f"Workload: "
                    f"{warning['workload_hours']:.1f} hours | "
                    f"Available: "
                    f"{warning['available_hours']:.1f} hours"
                )

        else:

            st.success(
                "✅ No overloaded days detected!"
            )

        st.divider()

        # ---------------- DAILY ANALYSIS ----------------

        st.subheader("📅 Daily Workload Analysis")

        for item in analysis:

            st.markdown(
                f"### {item['date']}"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.write(
                    f"📝 **Workload:** "
                    f"{item['workload_hours']:.1f} hours"
                )

            with col2:

                st.write(
                    f"⏰ **Available:** "
                    f"{item['available_hours']:.1f} hours"
                )

            with col3:

                if item["status"] == "Overloaded":

                    st.error(
                        "⚠️ Overloaded"
                    )

                else:

                    st.success(
                        "✅ Within Capacity"
                    )

            st.divider()

    finally:

        db.close()