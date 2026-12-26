import streamlit as st

from database import SessionLocal

from services.task_service import list_user_tasks
from services.availability_service import list_availability

from services.conflict_service import (
    find_deadline_conflicts,
    find_close_deadlines,
    find_insufficient_preparation
)


def show_conflict_page():

    st.title("⚠️ Deadline & Conflict Detection")

    st.write(
        "Detect deadline conflicts, close deadlines "
        "and insufficient preparation time."
    )

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.error("You must be logged in.")

        return

    db = SessionLocal()

    try:

        tasks = list_user_tasks(
            db,
            user_id
        )

        availability = list_availability(
            db,
            user_id
        )

        if not tasks:

            st.info(
                "No tasks available for conflict analysis."
            )

            return

        # ====================================================
        # SAME DEADLINE CONFLICTS
        # ====================================================

        st.subheader("🔴 Same Deadline Conflicts")

        deadline_conflicts = find_deadline_conflicts(
            tasks
        )

        if deadline_conflicts:

            for conflict in deadline_conflicts:

                st.error(
                    f"⚠️ {conflict['date']} — "
                    f"{conflict['task_count']} tasks "
                    f"due on the same day "
                    f"({conflict['total_hours']:.1f} hours total)."
                )

                for task in conflict["tasks"]:

                    st.write(
                        f"📝 {task.title} — "
                        f"{task.estimated_hours:.1f} hours"
                    )

        else:

            st.success(
                "✅ No same-day deadline conflicts found."
            )

        st.divider()

        # ====================================================
        # CLOSE DEADLINES
        # ====================================================

        st.subheader("🟠 Close Deadlines")

        close_deadlines = find_close_deadlines(
            tasks,
            days=2
        )

        if close_deadlines:

            for conflict in close_deadlines:

                st.warning(
                    f"⏰ **{conflict['task1'].title}** and "
                    f"**{conflict['task2'].title}** "
                    f"have deadlines only "
                    f"{conflict['days_apart']} day(s) apart."
                )

        else:

            st.success(
                "✅ No very close deadlines found."
            )

        st.divider()

        # ====================================================
        # INSUFFICIENT PREPARATION
        # ====================================================

        st.subheader(
            "⏳ Insufficient Preparation Time"
        )

        if not availability:

            st.warning(
                "Please set your study availability "
                "to check preparation time."
            )

        else:

            preparation_warnings = (
                find_insufficient_preparation(
                    tasks,
                    availability
                )
            )

            if preparation_warnings:

                for warning in preparation_warnings:

                    task = warning["task"]

                    st.error(
                        f"❌ **{task.title}** requires "
                        f"{warning['required_hours']:.1f} hours, "
                        f"but only "
                        f"{warning['available_hours']:.1f} hours "
                        f"are available before the deadline."
                    )

            else:

                st.success(
                    "✅ All pending tasks have enough "
                    "available preparation time."
                )

    finally:

        db.close()