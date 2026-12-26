import streamlit as st

from database import SessionLocal

from models.dependency import TaskDependency

from services.task_service import list_user_tasks
from services.availability_service import list_availability

from services.schedule_service import (
    generate_schedule,
    get_schedule_summary
)


def show_schedule_page():

    st.title("📅 Study Schedule")

    st.write(
        "Generate a study schedule based on "
        "deadlines, task importance, estimated effort, "
        "dependencies and daily study availability."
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

        # ------------------------------------------------
        # GET DEPENDENCIES
        # ------------------------------------------------

        task_ids = {
            task.id
            for task in tasks
        }

        dependencies = (
            db.query(TaskDependency)
            .filter(
                TaskDependency.task_id.in_(task_ids)
            )
            .all()
            if task_ids
            else []
        )

        # ------------------------------------------------
        # CHECK DATA
        # ------------------------------------------------

        if not tasks:

            st.info(
                "No tasks available. "
                "Please add some tasks first."
            )

            return

        if not availability:

            st.warning(
                "Please set your study availability first."
            )

            return

        # ------------------------------------------------
        # SHOW DEPENDENCY INFORMATION
        # ------------------------------------------------

        if dependencies:

            st.info(
                f"🔗 {len(dependencies)} task "
                f"dependency relationship(s) will be "
                f"considered while generating the schedule."
            )

            task_by_id = {
                task.id: task
                for task in tasks
            }

            with st.expander(
                "🔗 View Task Dependencies"
            ):

                for dependency in dependencies:

                    dependent_task = task_by_id.get(
                        dependency.task_id
                    )

                    prerequisite_task = task_by_id.get(
                        dependency.depends_on_task_id
                    )

                    if (
                        dependent_task
                        and prerequisite_task
                    ):

                        st.write(
                            f"**Task #{dependent_task.id} "
                            f"({dependent_task.title})** "
                            f"depends on "
                            f"**Task #{prerequisite_task.id} "
                            f"({prerequisite_task.title})**"
                        )

        # ------------------------------------------------
        # GENERATE BUTTON
        # ------------------------------------------------

        if st.button(
            "📅 Generate Study Schedule",
            use_container_width=True
        ):

            schedule, unscheduled = generate_schedule(
                tasks,
                availability,
                dependencies
            )

            st.session_state["generated_schedule"] = (
                schedule
            )

            st.session_state["unscheduled_tasks"] = (
                unscheduled
            )

        # ------------------------------------------------
        # GET SAVED SCHEDULE
        # ------------------------------------------------

        schedule = st.session_state.get(
            "generated_schedule",
            []
        )

        unscheduled = st.session_state.get(
            "unscheduled_tasks",
            []
        )

        # ------------------------------------------------
        # SHOW SCHEDULE
        # ------------------------------------------------

        if schedule:

            st.divider()

            st.subheader(
                "📚 Generated Study Schedule"
            )

            summary = get_schedule_summary(
                schedule
            )

            for day in sorted(summary.keys()):

                st.markdown(
                    f"### 📅 {day}"
                )

                st.write(
                    f"Total study time: "
                    f"**{summary[day]:.1f} hours**"
                )

                day_items = [
                    item
                    for item in schedule
                    if item["date"] == day
                ]

                for item in day_items:

                    st.write(
                        f"📝 **{item['task_title']}** "
                        f"(Task #{item['task_id']}) — "
                        f"{item['hours']:.1f} hours"
                    )

                st.divider()

        # ------------------------------------------------
        # UNSCHEDULED TASKS
        # ------------------------------------------------

        if unscheduled:

            st.subheader(
                "⚠️ Unscheduled Tasks"
            )

            st.warning(
                "The following tasks could not "
                "be completely scheduled before "
                "their deadlines."
            )

            for item in unscheduled:

                reason = item.get(
                    "reason"
                )

                st.error(
                    f"📝 **{item['task_title']}** "
                    f"(Task #{item['task_id']}) — "
                    f"{item['remaining_hours']:.1f} "
                    f"hours remaining"
                )

                if reason:

                    st.caption(
                        f"Reason: {reason}"
                    )

        elif schedule:

            st.success(
                "✅ All pending tasks were "
                "successfully scheduled!"
            )

    finally:

        db.close()