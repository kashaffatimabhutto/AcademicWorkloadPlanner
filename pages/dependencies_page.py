import streamlit as st

from database import SessionLocal

from services.task_service import list_user_tasks

from services.dependency_service import (
    add_dependency,
    list_task_dependencies,
    remove_dependency
)


def show_dependencies_page():

    st.title("🔗 Task Dependencies")

    st.write(
        "Set which tasks must be completed before another task."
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

        if len(tasks) < 2:

            st.warning(
                "Please add at least two tasks "
                "to create a dependency."
            )

            return

        # ------------------------------------------------
        # ADD DEPENDENCY
        # ------------------------------------------------

        st.subheader("➕ Add Dependency")

        task_options = {
            f"{task.title} (ID: {task.id})": task.id
            for task in tasks
        }

        task_names = list(
            task_options.keys()
        )

        task_name = st.selectbox(
            "Task",
            task_names
        )

        dependency_name = st.selectbox(
            "Depends On",
            task_names
        )

        if st.button(
            "🔗 Add Dependency",
            use_container_width=True
        ):

            task_id = task_options[
                task_name
            ]

            depends_on_task_id = task_options[
                dependency_name
            ]

            dependency, message = add_dependency(
                db,
                user_id,
                task_id,
                depends_on_task_id
            )

            if dependency:

                st.success(message)

                st.rerun()

            else:

                st.error(message)

        st.divider()

        # ------------------------------------------------
        # CURRENT DEPENDENCIES
        # ------------------------------------------------

        st.subheader("📋 Current Dependencies")

        for task in tasks:

            dependencies = list_task_dependencies(
                db,
                task.id
            )

            if not dependencies:

                continue

            st.markdown(
                f"### 📝 {task.title}"
            )

            for dependency in dependencies:

                required_task = next(
                    (
                        t
                        for t in tasks
                        if t.id == dependency.depends_on_task_id
                    ),
                    None
                )

                if required_task:

                    st.write(
                        f"➡️ Depends on: "
                        f"**{required_task.title}**"
                    )

                    if st.button(
                        "🗑️ Remove Dependency",
                        key=(
                            f"remove_dependency_"
                            f"{task.id}_"
                            f"{required_task.id}"
                        )
                    ):

                        success, message = remove_dependency(
                            db,
                            task.id,
                            required_task.id
                        )

                        if success:

                            st.success(message)

                            st.rerun()

                        else:

                            st.error(message)

            st.divider()

    finally:

        db.close()