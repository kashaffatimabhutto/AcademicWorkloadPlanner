import streamlit as st

from database import SessionLocal

from services.task_service import list_user_tasks
from services.course_service import list_user_courses

from services.analytics_service import (
    get_task_statistics,
    calculate_completion_percentage,
    calculate_remaining_workload,
    get_overdue_tasks
)


def show_analytics_page():

    st.title("📈 Academic Analytics")

    st.write(
        "View your academic progress, task statistics "
        "and remaining workload."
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

        courses = list_user_courses(
            db,
            user_id
        )

        # ====================================================
        # TASK STATISTICS
        # ====================================================

        statistics = get_task_statistics(
            tasks
        )

        completion_percentage = (
            calculate_completion_percentage(
                tasks
            )
        )

        remaining_workload = (
            calculate_remaining_workload(
                tasks
            )
        )

        overdue_tasks = get_overdue_tasks(
            tasks
        )


        # ====================================================
        # OVERVIEW
        # ====================================================

        st.subheader("📊 Task Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "📝 Total Tasks",
                statistics["total"]
            )

        with col2:

            st.metric(
                "✅ Completed",
                statistics["completed"]
            )

        with col3:

            st.metric(
                "⏰ Pending",
                statistics["pending"]
            )

        with col4:

            st.metric(
                "🔄 In Progress",
                statistics["in_progress"]
            )


        st.divider()


        # ====================================================
        # PROGRESS
        # ====================================================

        st.subheader("🎯 Completion Progress")

        st.metric(
            "Completion Percentage",
            f"{completion_percentage:.1f}%"
        )

        st.progress(
            int(completion_percentage)
        )


        st.divider()


        # ====================================================
        # WORKLOAD
        # ====================================================

        st.subheader("📚 Remaining Workload")

        st.metric(
            "Estimated Remaining Work",
            f"{remaining_workload:.1f} hours"
        )


        st.divider()


        # ====================================================
        # COURSES
        # ====================================================

        st.subheader("📚 Course Overview")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Total Courses",
                len(courses)
            )

        with col2:

            st.metric(
                "Total Tasks",
                len(tasks)
            )


        st.divider()


        # ====================================================
        # OVERDUE TASKS
        # ====================================================

        st.subheader("🔴 Overdue Tasks")

        st.metric(
            "Overdue Tasks",
            statistics["overdue"]
        )

        if overdue_tasks:

            for task in overdue_tasks:

                st.error(
                    f"📝 **{task.title}** — "
                    f"Deadline: "
                    f"{task.deadline.strftime('%Y-%m-%d')} — "
                    f"{task.estimated_hours:.1f} hours"
                )

        else:

            st.success(
                "✅ No overdue tasks!"
            )


        st.divider()


        # ====================================================
        # STATUS SUMMARY
        # ====================================================

        st.subheader("📋 Status Summary")

        st.write(
            f"✅ Completed Tasks: "
            f"**{statistics['completed']}**"
        )

        st.write(
            f"⏰ Pending Tasks: "
            f"**{statistics['pending']}**"
        )

        st.write(
            f"🔄 In Progress Tasks: "
            f"**{statistics['in_progress']}**"
        )

        st.write(
            f"🔴 Overdue Tasks: "
            f"**{statistics['overdue']}**"
        )


    finally:

        db.close()