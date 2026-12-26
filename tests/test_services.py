from datetime import datetime, timedelta

from services.priority_service import (
    calculate_priority,
    get_priority_label
)

from services.workload_service import (
    calculate_daily_workload,
    analyze_workload
)

from services.conflict_service import (
    find_deadline_conflicts,
    find_close_deadlines
)

from services.analytics_service import (
    calculate_completion_percentage,
    calculate_remaining_workload
)


# ============================================================
# SIMPLE TEST TASK CLASS
# ============================================================

class FakeTask:

    def __init__(
        self,
        title,
        deadline,
        importance,
        estimated_hours,
        status="Pending"
    ):
        self.id = 1
        self.title = title
        self.deadline = deadline
        self.importance = importance
        self.estimated_hours = estimated_hours
        self.status = status


# ============================================================
# PRIORITY TESTS
# ============================================================

def test_priority_calculation():

    task = FakeTask(
        title="Assignment",
        deadline=datetime.now() + timedelta(days=1),
        importance=5,
        estimated_hours=4
    )

    score = calculate_priority(task)

    assert score > 0


def test_priority_label():

    assert get_priority_label(20) == "🔴 High Priority"

    assert get_priority_label(14) == "🟠 Medium Priority"

    assert get_priority_label(8) == "🟢 Low Priority"


# ============================================================
# WORKLOAD TESTS
# ============================================================

def test_daily_workload():

    deadline = datetime.now() + timedelta(days=1)

    task1 = FakeTask(
        "Task 1",
        deadline,
        3,
        2
    )

    task2 = FakeTask(
        "Task 2",
        deadline,
        4,
        3
    )

    workload = calculate_daily_workload(
        [task1, task2]
    )

    day = deadline.date()

    assert workload[day] == 5


def test_completed_task_not_in_workload():

    deadline = datetime.now() + timedelta(days=1)

    task = FakeTask(
        "Completed Task",
        deadline,
        5,
        4,
        status="Completed"
    )

    workload = calculate_daily_workload(
        [task]
    )

    assert workload == {}


# ============================================================
# CONFLICT TESTS
# ============================================================

def test_same_deadline_conflict():

    deadline = datetime.now() + timedelta(days=2)

    task1 = FakeTask(
        "Assignment 1",
        deadline,
        4,
        2
    )

    task2 = FakeTask(
        "Assignment 2",
        deadline,
        5,
        3
    )

    conflicts = find_deadline_conflicts(
        [task1, task2]
    )

    assert len(conflicts) == 1

    assert conflicts[0]["task_count"] == 2

    assert conflicts[0]["total_hours"] == 5


def test_close_deadlines():

    deadline1 = datetime.now() + timedelta(days=2)

    deadline2 = datetime.now() + timedelta(days=3)

    task1 = FakeTask(
        "Task 1",
        deadline1,
        3,
        2
    )

    task2 = FakeTask(
        "Task 2",
        deadline2,
        3,
        2
    )

    conflicts = find_close_deadlines(
        [task1, task2]
    )

    assert len(conflicts) == 1


# ============================================================
# ANALYTICS TESTS
# ============================================================

def test_completion_percentage():

    deadline = datetime.now() + timedelta(days=5)

    task1 = FakeTask(
        "Completed",
        deadline,
        3,
        2,
        status="Completed"
    )

    task2 = FakeTask(
        "Pending",
        deadline,
        3,
        2,
        status="Pending"
    )

    percentage = calculate_completion_percentage(
        [task1, task2]
    )

    assert percentage == 50


def test_remaining_workload():

    deadline = datetime.now() + timedelta(days=5)

    task1 = FakeTask(
        "Completed",
        deadline,
        3,
        4,
        status="Completed"
    )

    task2 = FakeTask(
        "Pending",
        deadline,
        3,
        3,
        status="Pending"
    )

    remaining = calculate_remaining_workload(
        [task1, task2]
    )

    assert remaining == 3


# ============================================================
# DEPENDENCY TEST
# ============================================================

def test_dependency_blocks_completion(monkeypatch):

    from services import task_service

    class FakeDependency:

        def __init__(self):
            self.depends_on_task_id = 5

    prerequisite = FakeTask(
        "Lab Task 3",
        datetime.now() + timedelta(days=5),
        3,
        2,
        status="Pending"
    )

    prerequisite.id = 5

    dependent = FakeTask(
        "Project Work 4",
        datetime.now() + timedelta(days=5),
        4,
        3,
        status="Pending"
    )

    dependent.id = 6

    monkeypatch.setattr(
        task_service,
        "get_tasks_by_user",
        lambda db, user_id: [
            prerequisite,
            dependent
        ]
    )

    monkeypatch.setattr(
        task_service,
        "get_dependencies_for_task",
        lambda db, task_id: [
            FakeDependency()
        ]
    )

    updated_task, message = task_service.change_task_status(
        None,
        6,
        1,
        "Completed"
    )

    assert updated_task is None

    assert (
        "Complete prerequisite task(s) first"
        in message
    )