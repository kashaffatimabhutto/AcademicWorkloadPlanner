import streamlit as st

from database import engine, Base, SessionLocal

from pages.auth import show_auth_page
from pages.courses import show_courses_page
from pages.tasks_page import show_tasks_page
from pages.availability_page import show_availability_page
from pages.workload_page import show_workload_page
from pages.schedule_page import show_schedule_page
from pages.dependencies_page import show_dependencies_page
from pages.conflict_page import show_conflict_page
from pages.analytics_page import show_analytics_page

from services.course_service import list_user_courses
from services.task_service import list_user_tasks


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Academic Workload Planner",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DATABASE
# ============================================================

Base.metadata.create_all(bind=engine)


# ============================================================
# SESSION STATE
# ============================================================

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if "user_id" not in st.session_state:
    st.session_state["user_id"] = None

if "username" not in st.session_state:
    st.session_state["username"] = None

if "access_token" not in st.session_state:
    st.session_state["access_token"] = None

if "page" not in st.session_state:
    st.session_state["page"] = "dashboard"

if "generated_schedule" not in st.session_state:
    st.session_state["generated_schedule"] = []

if "unscheduled_tasks" not in st.session_state:
    st.session_state["unscheduled_tasks"] = []


# ============================================================
# LOGIN CHECK
# ============================================================

if not st.session_state["logged_in"]:

    show_auth_page()

    st.stop()


# ============================================================
# GET USER DATA
# ============================================================

user_id = st.session_state["user_id"]

db = SessionLocal()

try:

    courses = list_user_courses(
        db,
        user_id
    )

    tasks = list_user_tasks(
        db,
        user_id
    )

finally:

    db.close()


# ============================================================
# CALCULATE STATISTICS
# ============================================================

total_courses = len(courses)

total_tasks = len(tasks)

pending_tasks = sum(
    1
    for task in tasks
    if task.status == "Pending"
)

completed_tasks = sum(
    1
    for task in tasks
    if task.status == "Completed"
)

if total_tasks > 0:

    completion_percentage = (
        completed_tasks / total_tasks
    ) * 100

else:

    completion_percentage = 0


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("🎓 AWP")

    st.caption(
        "Academic Workload Planner"
    )

    st.divider()

    st.subheader("Navigation")


    # Dashboard
    if st.button(
        "🏠 Dashboard",
        use_container_width=True
    ):

        st.session_state["page"] = "dashboard"

        st.rerun()


    # Courses
    if st.button(
        "📚 Courses",
        use_container_width=True
    ):

        st.session_state["page"] = "courses"

        st.rerun()


    # Tasks
    if st.button(
        "📝 Tasks",
        use_container_width=True
    ):

        st.session_state["page"] = "tasks"

        st.rerun()


    # Availability
    if st.button(
        "⏰ Availability",
        use_container_width=True
    ):

        st.session_state["page"] = "availability"

        st.rerun()


    # Workload
    if st.button(
        "📊 Workload",
        use_container_width=True
    ):

        st.session_state["page"] = "workload"

        st.rerun()


    # Schedule
    if st.button(
        "📅 Schedule",
        use_container_width=True
    ):

        st.session_state["page"] = "schedule"

        st.rerun()


    # Dependencies
    if st.button(
        "🔗 Dependencies",
        use_container_width=True
    ):

        st.session_state["page"] = "dependencies"

        st.rerun()


    # Conflicts
    if st.button(
        "⚠️ Conflicts",
        use_container_width=True
    ):

        st.session_state["page"] = "conflicts"

        st.rerun()


    # Analytics
    if st.button(
        "📈 Analytics",
        use_container_width=True
    ):

        st.session_state["page"] = "analytics"

        st.rerun()


    st.divider()


    # User
    st.write(
        f"👤 **{st.session_state['username']}**"
    )


    # Logout
    if st.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state["logged_in"] = False

        st.session_state["user_id"] = None

        st.session_state["username"] = None

        st.session_state["access_token"] = None

        st.session_state["generated_schedule"] = []

        st.session_state["unscheduled_tasks"] = []

        st.session_state["page"] = "dashboard"

        st.rerun()


# ============================================================
# PAGE ROUTING
# ============================================================

if st.session_state["page"] == "courses":

    show_courses_page()

    st.stop()


if st.session_state["page"] == "tasks":

    show_tasks_page()

    st.stop()


if st.session_state["page"] == "availability":

    show_availability_page()

    st.stop()


if st.session_state["page"] == "workload":

    show_workload_page()

    st.stop()


if st.session_state["page"] == "schedule":

    show_schedule_page()

    st.stop()


if st.session_state["page"] == "dependencies":

    show_dependencies_page()

    st.stop()


if st.session_state["page"] == "conflicts":

    show_conflict_page()

    st.stop()


if st.session_state["page"] == "analytics":

    show_analytics_page()

    st.stop()


# ============================================================
# DASHBOARD
# ============================================================

st.title(
    "🎓 Academic Workload Planner"
)

st.write(
    "Organize your courses, tasks, deadlines "
    "and study workload in one place."
)

st.success(
    f"Welcome, {st.session_state['username']}! "
    "Your academic workspace is ready."
)


# ============================================================
# OVERVIEW
# ============================================================

st.markdown(
    "## 📊 Your Overview"
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "📚 Courses",
        total_courses
    )

with col2:

    st.metric(
        "📝 Total Tasks",
        total_tasks
    )

with col3:

    st.metric(
        "⏰ Pending Tasks",
        pending_tasks
    )

with col4:

    st.metric(
        "🎯 Completion",
        f"{completion_percentage:.0f}%"
    )


# ============================================================
# QUICK ACTIONS
# ============================================================

st.markdown(
    "## ⚡ Quick Actions"
)

col1, col2, col3 = st.columns(3)

with col1:

    if st.button(
        "➕ Add Course",
        use_container_width=True
    ):

        st.session_state["page"] = "courses"

        st.rerun()


with col2:

    if st.button(
        "📝 Add Task",
        use_container_width=True
    ):

        st.session_state["page"] = "tasks"

        st.rerun()


with col3:

    if st.button(
        "⏰ Set Availability",
        use_container_width=True
    ):

        st.session_state["page"] = "availability"

        st.rerun()


# ============================================================
# RECENT TASKS
# ============================================================

st.markdown(
    "## 📝 Recent Tasks"
)

if not tasks:

    st.info(
        "No tasks added yet."
    )

else:

    for task in tasks[:5]:

        course = next(
            (
                course
                for course in courses
                if course.id == task.course_id
            ),
            None
        )

        if course:

            course_text = (
                f"{course.name} ({course.code})"
            )

        else:

            course_text = "Unknown Course"

        st.subheader(
            f"📝 {task.title}"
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
            f"**Status:** {task.status}"
        )

        st.divider()


# ============================================================
# GET STARTED
# ============================================================

st.markdown(
    "## 🚀 Get Started"
)

st.info(
    "Start by adding your courses and academic tasks. "
    "Then set your study availability, analyze workload, "
    "generate a study schedule, manage task dependencies, "
    "detect deadline conflicts and track your progress."
)