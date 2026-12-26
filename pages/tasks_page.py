import streamlit as st
from datetime import datetime

from database import SessionLocal

from services.task_service import (
    add_task,
    list_user_tasks,
    change_task_status,
    remove_task
)

from services.course_service import list_user_courses

from services.priority_service import (
    calculate_priority,
    get_priority_label
)


def show_tasks_page():

    st.title("📝 Tasks")
    st.write("Manage your academic tasks and deadlines.")

    user_id = st.session_state.get("user_id")

    if not user_id:
        st.error("You must be logged in.")
        return

    db = SessionLocal()

    try:

        courses = list_user_courses(
            db,
            user_id
        )

        if not courses:
            st.warning(
                "Please add a course first."
            )
            return

        course_options = {
            f"{course.name} ({course.code})": course.id
            for course in courses
        }

        # ====================================================
        # ADD TASK
        # ====================================================

        st.subheader("➕ Add Task")

        title = st.text_input(
            "Task Title",
            placeholder="e.g. Database Assignment"
        )

        course_name = st.selectbox(
            "Course",
            list(course_options.keys())
        )

        deadline = st.date_input(
            "Deadline"
        )

        importance = st.slider(
            "Importance",
            min_value=1,
            max_value=5,
            value=3
        )

        estimated_hours = st.number_input(
            "Estimated Effort (Hours)",
            min_value=0.5,
            max_value=100.0,
            value=2.0,
            step=0.5
        )

        if st.button(
            "Add Task",
            use_container_width=True
        ):

            deadline_datetime = datetime.combine(
                deadline,
                datetime.min.time()
            )

            task, message = add_task(
                db,
                user_id,
                course_options[course_name],
                title,
                deadline_datetime,
                importance,
                estimated_hours
            )

            if task:

                st.success(message)

                st.rerun()

            else:

                st.error(message)

        st.divider()

        # ====================================================
        # TASK LIST
        # ====================================================

        st.subheader("📋 Your Tasks")

        tasks = list_user_tasks(
            db,
            user_id
        )

        if not tasks:

            st.info(
                "No tasks added yet."
            )

        for task in tasks:

            course = next(
                (
                    c for c in courses
                    if c.id == task.course_id
                ),
                None
            )

            course_text = (
                f"{course.name} ({course.code})"
                if course
                else "Unknown Course"
            )

            # =================================================
            # PRIORITY
            # =================================================

            priority_score = calculate_priority(
                task
            )

            priority_label = get_priority_label(
                priority_score
            )

            # =================================================
            # TASK DETAILS
            # =================================================

            st.markdown(
                f"### 📝 {task.title}"
            )

            st.write(
                f"**Course:** {course_text}"
            )

            st.write(
                f"**Deadline:** "
                f"{task.deadline.strftime('%Y-%m-%d')}"
            )

            st.write(
                f"**Importance:** "
                f"{task.importance}/5"
            )

            st.write(
                f"**Estimated Effort:** "
                f"{task.estimated_hours} hours"
            )

            st.write(
                f"**Priority Score:** "
                f"{priority_score}"
            )

            st.write(
                f"**Priority:** "
                f"{priority_label}"
            )

            # =================================================
            # STATUS
            # =================================================

            status_options = [
                "Pending",
                "In Progress",
                "Completed"
            ]

            current_index = (
                status_options.index(task.status)
                if task.status in status_options
                else 0
            )

            new_status = st.selectbox(
                "Status",
                status_options,
                index=current_index,
                key=f"status_{task.id}"
            )

            if st.button(
                "Update Status",
                key=f"update_{task.id}"
            ):

                updated_task, message = change_task_status(
                    db,
                    task.id,
                    user_id,
                    new_status
                )

                # ---------------------------------------------
                # SUCCESS
                # ---------------------------------------------

                if updated_task:

                    st.success(message)

                    st.rerun()

                # ---------------------------------------------
                # ERROR / DEPENDENCY BLOCK
                # ---------------------------------------------

                else:

                    st.error(message)

            # =================================================
            # DELETE TASK
            # =================================================

            if st.button(
                "🗑️ Delete Task",
                key=f"delete_{task.id}"
            ):

                success, message = remove_task(
                    db,
                    task.id,
                    user_id
                )

                if success:

                    st.success(message)

                    st.rerun()

                else:

                    st.error(message)

            st.divider()

    finally:

        db.close()