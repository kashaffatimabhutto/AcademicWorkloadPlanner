import streamlit as st

from database import SessionLocal

from services.course_service import (
    add_course,
    list_user_courses,
    remove_course
)


def show_courses_page():

    st.title("📚 Courses")

    st.write(
        "Manage the courses for your academic workload."
    )

    user_id = st.session_state.get("user_id")

    if not user_id:

        st.error("You must be logged in.")

        return

    # ---------------- ADD COURSE ----------------

    st.subheader("➕ Add Course")

    col1, col2 = st.columns(2)

    with col1:

        course_name = st.text_input(
            "Course Name",
            placeholder="e.g. Software Engineering"
        )

    with col2:

        course_code = st.text_input(
            "Course Code",
            placeholder="e.g. CSC3109"
        )

    if st.button(
        "Add Course",
        use_container_width=True
    ):

        db = SessionLocal()

        try:

            course, message = add_course(
                db,
                user_id,
                course_name,
                course_code
            )

            if course:

                st.success(message)

                st.rerun()

            else:

                st.error(message)

        finally:

            db.close()


    st.divider()


    # ---------------- YOUR COURSES ----------------

    st.subheader("📖 Your Courses")

    db = SessionLocal()

    try:

        courses = list_user_courses(
            db,
            user_id
        )

        if not courses:

            st.info(
                "You have not added any courses yet."
            )

        else:

            for course in courses:

                st.markdown(
                    f"### 📚 {course.name}"
                )

                st.write(
                    f"**Course Code:** {course.code}"
                )

                if st.button(
                    "🗑️ Delete Course",
                    key=f"delete_course_{course.id}"
                ):

                    success, message = remove_course(
                        db,
                        user_id,
                        course.id
                    )

                    if success:

                        st.success(message)

                        st.rerun()

                    else:

                        st.error(message)

                st.divider()

    finally:

        db.close()