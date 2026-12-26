import random
from datetime import datetime, timedelta

from database import Base, SessionLocal, engine
from models.user import User
from models.course import Course
from models.task import Task
from services.auth_service import hash_password


# Create database tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()


# -------------------------------------------------
# DEMO USERS
# -------------------------------------------------

demo_users = [
    {
        "username": "demo_student1",
        "password": "demo123"
    },
    {
        "username": "demo_student2",
        "password": "demo123"
    }
]


# -------------------------------------------------
# DEMO COURSES
# -------------------------------------------------

course_data = [
    ("Software Engineering", "CSC3109"),
    ("Compiler Construction", "CSC3201"),
    ("Database Management", "CSC3107"),
    ("Operating Systems", "CSC3105"),
    ("Computer Networks", "CSC3106"),
    ("Web Engineering", "CSC3110"),
    ("Artificial Intelligence", "CSC3203"),
]


# -------------------------------------------------
# DEMO TASK TITLES
# -------------------------------------------------

task_titles = [
    "Assignment",
    "Quiz Preparation",
    "Lab Task",
    "Project Work",
    "Research Report",
    "Presentation",
    "Midterm Preparation",
    "Final Project",
    "Programming Task",
    "Chapter Revision",
    "Case Study",
    "Practical Work",
]


# -------------------------------------------------
# CREATE DEMO DATA
# -------------------------------------------------

try:

    created_users = 0
    created_courses = 0
    created_tasks = 0

    for user_data in demo_users:

        # Check whether demo user already exists
        existing_user = (
            db.query(User)
            .filter(User.username == user_data["username"])
            .first()
        )

        if existing_user:
            print(
                f"User '{user_data['username']}' already exists. "
                "Skipping."
            )
            continue

        # Create user
        user = User(
            username=user_data["username"],
            password_hash=hash_password(user_data["password"])
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        created_users += 1

        print(f"\nCreated user: {user.username}")

        # -------------------------------------------------
        # CREATE 7 COURSES FOR EACH USER
        # -------------------------------------------------

        for course_name, course_code in course_data:

            course = Course(
                user_id=user.id,
                name=course_name,
                code=course_code
            )

            db.add(course)
            db.commit()
            db.refresh(course)

            created_courses += 1

            print(
                f"  Created course: "
                f"{course.name} ({course.code})"
            )

            # -------------------------------------------------
            # CREATE 8 TASKS FOR EACH COURSE
            # -------------------------------------------------

            for task_number in range(8):

                title_base = task_titles[
                    task_number % len(task_titles)
                ]

                task_title = (
                    f"{title_base} {task_number + 1}"
                )

                # Deadline between 1 and 30 days from now
                deadline = datetime.now() + timedelta(
                    days=random.randint(1, 30)
                )

                importance = random.randint(1, 5)

                estimated_hours = round(
                    random.uniform(1.0, 6.0),
                    1
                )

                # Most demo tasks remain pending
                statuses = [
                    "Pending",
                    "Pending",
                    "Pending",
                    "In Progress",
                    "Completed"
                ]

                status = random.choice(statuses)

                task = Task(
                    user_id=user.id,
                    course_id=course.id,
                    title=task_title,
                    deadline=deadline,
                    importance=importance,
                    estimated_hours=estimated_hours,
                    status=status
                )

                db.add(task)
                db.commit()

                created_tasks += 1

    print("\n" + "=" * 50)
    print("DEMO DATA CREATED SUCCESSFULLY")
    print("=" * 50)

    print(f"Users created   : {created_users}")
    print(f"Courses created : {created_courses}")
    print(f"Tasks created   : {created_tasks}")

    print("\nDemo Login Accounts:")
    print("--------------------")
    print("Username: demo_student1")
    print("Password: demo123")
    print()
    print("Username: demo_student2")
    print("Password: demo123")

except Exception as error:

    db.rollback()

    print("\nERROR:")
    print(error)

finally:

    db.close()