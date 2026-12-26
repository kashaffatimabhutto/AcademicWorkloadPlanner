# Software Requirements Specification (SRS)

## Academic Workload Planner

**Student:** Kashaf Fatima  
**Roll No:** 2412122  
**Course:** CSC3109 – Introduction to Software Engineering  
**Instructor:** Abdul Muqtadar  
**University:** SZABIST University Larkana  
**Project:** Academic Workload Planner  

---

# 1. Introduction

## 1.1 Purpose

The Academic Workload Planner is a multi-user academic planning application designed to help students manage courses, academic tasks, deadlines and study availability.

The system helps students prioritize tasks, analyze workload, identify deadline conflicts, generate study schedules, manage task dependencies and monitor academic progress.

The application is implemented using Python and Streamlit with a local SQLite database.

---

# 2. Project Scope

## 2.1 In Scope

The system provides:

- Multi-user registration and login
- Password hashing
- JWT-based authentication
- Course management
- Academic task management
- Task priority calculation
- Daily study availability management
- Workload analysis
- Deadline and conflict detection
- Study schedule generation
- Task dependency management
- Academic progress analytics
- Automated unit and integration testing
- Git and GitHub version control
- GitHub Actions Continuous Integration (CI)

## 2.2 Out of Scope

The following are outside the scope of this project:

- Cloud deployment
- Third-party API integration
- Advanced AI/ML models
- Mobile application
- Commercial production deployment
- CI/CD deployment pipeline

---

# 3. Stakeholders

## 3.1 Student / End User

The student uses the system to:

- Create an account
- Manage courses
- Add and manage academic tasks
- Set study availability
- View workload
- Generate study schedules
- Manage dependencies
- Detect conflicts
- Monitor progress

## 3.2 Instructor

The instructor evaluates the project according to the required software engineering, testing, documentation, Git/GitHub and CI requirements.

---

# 4. User Roles

## 4.1 Student

The primary system user.

The student can:

- Register and log in
- Manage personal courses
- Manage personal tasks
- Set availability
- Analyze workload
- Generate schedules
- Manage task dependencies
- View conflicts
- View analytics
- Logout

User data is isolated using the authenticated user's ID.

---

# 5. Functional Requirements

## FR-01: Course and Task Management

The system shall allow users to create and maintain courses and academic tasks.

A course contains:

- Course name
- Course code

A task contains:

- Task title
- Course
- Deadline
- Importance
- Estimated effort
- Status

Supported task statuses include:

- Pending
- In Progress
- Completed

Users can also delete courses and tasks.

---

## FR-02: Smart Priority Management

The system shall calculate a priority score for each task.

The priority calculation considers:

- Urgency
- Importance
- Estimated effort

The priority score is used to classify tasks as:

- High Priority
- Medium Priority
- Low Priority

Urgency increases as the deadline becomes closer.

---

## FR-03: Workload Analysis

The system shall calculate academic workload based on estimated task effort.

The system compares:

- Required workload
- Available study hours

The system identifies overloaded days when workload exceeds available study capacity.

---

## FR-04: Deadline and Conflict Detection

The system shall identify planning conflicts including:

- Multiple tasks with the same deadline
- Tasks with close deadlines
- Tasks with insufficient preparation time
- Overloaded workload periods

The system displays warnings to the user when conflicts are detected.

---

## FR-05: Study Schedule Generation

The system shall generate a suggested study schedule.

The scheduling process considers:

- Task importance
- Task deadlines
- Estimated effort
- Daily study capacity

The system does not allocate more study hours than the configured daily capacity.

Tasks that cannot be fully scheduled are reported as unscheduled.

---

## FR-06: Task Dependencies

The system shall allow users to create prerequisite relationships between tasks.

For example:

Task B depends on Task A.

The system prevents a task from depending on itself.

Only tasks belonging to the authenticated user can be connected through dependencies.

---

## FR-07: Progress Analytics

The system shall provide calculated academic progress information including:

- Total tasks
- Completed tasks
- Pending tasks
- In-progress tasks
- Overdue tasks
- Remaining workload
- Completion percentage
- Total courses

All values are calculated from stored application data.

---

## FR-08: Account Registration and Login

The system shall allow users to create accounts and authenticate using valid credentials.

The system shall:

- Validate username and password
- Prevent duplicate usernames
- Require passwords of appropriate length
- Hash passwords before storing them
- Never store plaintext passwords

---

## FR-09: JWT Authentication

After successful login, the system shall generate a signed JWT.

The JWT contains:

- User ID (`sub`)
- Issue time (`iat`)
- Expiry time (`exp`)

The system validates the token signature and expiry.

Malformed or invalid tokens are safely rejected.

---

## FR-10: Streamlit Dashboards and Navigation

The system shall provide separate Streamlit views for major workflows.

The application includes:

- Dashboard
- Courses
- Tasks
- Availability
- Workload
- Schedule
- Dependencies
- Conflicts
- Analytics
- Authentication

Authenticated users can access their own academic workspace.

---

## FR-11: Logout and Session Handling

The system shall provide a logout function.

Logout clears:

- Login state
- User ID
- Username
- Access token
- Generated schedule information

After logout, the user is returned to the authentication page.

---

# 6. Non-Functional Requirements

## NFR-01: Usability

The application should provide understandable workflows for students without requiring specialist technical knowledge.

## NFR-02: Maintainability

The application separates:

- Presentation
- Business logic
- Data access

## NFR-03: Modularity

Priority, workload, scheduling, dependency, conflict and analytics functionality are implemented as separate services.

## NFR-04: Reliability

The system validates user input and safely handles invalid values.

## NFR-05: Data Integrity

User-owned courses and tasks are associated with the correct user ID.

## NFR-06: Portability

The application can be executed locally using Python, a virtual environment and the documented dependencies.

## NFR-07: Traceability

Requirements are mapped to implementation modules and automated tests.

## NFR-08: Privacy

Users should only access their own courses, tasks, availability and academic information.

---

# 7. System Constraints

The system has the following constraints:

- Python is used for implementation.
- Streamlit is used for the user interface.
- SQLite is used as the local relational database.
- JWT is used for authentication.
- The application runs locally.
- Internet access is not required for normal application operation.
- No third-party APIs are required.
- The system is not designed as a mobile application.

---

# 8. Assumptions

The system assumes that:

- Students provide correct academic information.
- Users enter realistic estimated task effort.
- Users configure their available study hours.
- Deadlines are entered correctly.
- The local database is accessible to the application.
- Users keep their login credentials private.

---

# 9. Use Cases

## UC-01: Register Account

**Actor:** Student

**Steps:**
1. Student opens the application.
2. Student selects Register.
3. Student enters username and password.
4. System validates the information.
5. System hashes the password.
6. System creates the account.

**Result:** Account is created successfully.

---

## UC-02: Login

**Actor:** Student

**Steps:**
1. Student enters username and password.
2. System verifies credentials.
3. System creates a JWT.
4. System stores authentication state.
5. Student enters the dashboard.

**Result:** Authenticated session is created.

---

## UC-03: Add Course

**Actor:** Student

**Steps:**
1. Student opens Courses.
2. Student enters course name and code.
3. Student selects Add Course.
4. System stores the course for the authenticated user.

**Result:** Course appears in the user's course list.

---

## UC-04: Add Task

**Actor:** Student

**Steps:**
1. Student opens Tasks.
2. Student enters task information.
3. Student selects Add Task.
4. System validates the input.
5. System stores the task.
6. System calculates its priority when displayed.

**Result:** Task appears in the user's task list.

---

## UC-05: Analyze Workload

**Actor:** Student

**Steps:**
1. Student configures study availability.
2. Student opens Workload.
3. System calculates workload.
4. System compares workload with available capacity.
5. System displays overloaded days.

**Result:** Student can identify workload problems.

---

## UC-06: Generate Schedule

**Actor:** Student

**Steps:**
1. Student adds tasks.
2. Student configures availability.
3. Student opens Schedule.
4. Student selects Generate Study Schedule.
5. System allocates available study hours.
6. System reports unscheduled work if necessary.

**Result:** A suggested study schedule is displayed.

---

## UC-07: Manage Dependencies

**Actor:** Student

**Steps:**
1. Student opens Dependencies.
2. Student selects a task.
3. Student selects its prerequisite task.
4. System validates the relationship.
5. System stores the dependency.

**Result:** Dependency is displayed.

---

## UC-08: View Analytics

**Actor:** Student

**Steps:**
1. Student opens Analytics.
2. System retrieves task data.
3. System calculates progress statistics.
4. System displays completion and workload information.

**Result:** Student can monitor academic progress.

---

## UC-09: Logout

**Actor:** Student

**Steps:**
1. Student selects Logout.
2. System clears authentication state.
3. System clears the access token.
4. System returns to authentication.

**Result:** User is logged out.

---

# 10. User Stories

### US-01
As a student, I want to create an account so that I can maintain my own academic data.

### US-02
As a student, I want to add courses so that I can organize tasks by course.

### US-03
As a student, I want to add tasks with deadlines and estimated effort so that I can plan my academic work.

### US-04
As a student, I want tasks to receive priority scores so that I know what to work on first.

### US-05
As a student, I want to define my daily study availability so that workload can be compared with my capacity.

### US-06
As a student, I want conflict detection so that I can identify problematic deadlines.

### US-07
As a student, I want a generated schedule so that I can organize available study time.

### US-08
As a student, I want task dependencies so that prerequisite relationships can be managed.

### US-09
As a student, I want progress analytics so that I can monitor completion and remaining workload.

### US-10
As a student, I want secure login and logout so that my academic information remains protected.

---

# 11. Acceptance Criteria

The system is considered acceptable when:

1. A new user can register successfully.
2. Duplicate usernames are rejected.
3. Passwords are stored as hashes rather than plaintext.
4. A valid user can log in.
5. A JWT is generated after successful login.
6. Invalid JWT tokens are rejected.
7. Users can create courses.
8. Users can create and manage tasks.
9. Task priority is calculated from urgency, importance and effort.
10. Workload is compared against study availability.
11. Deadline conflicts are detected.
12. Study schedules respect configured daily capacity.
13. Unscheduled tasks are reported.
14. Task dependencies can be created and removed.
15. Academic progress statistics are calculated from stored data.
16. Logout clears authentication state.
17. Automated tests pass successfully.
18. GitHub Actions executes the automated tests successfully.

---

# 12. Testing Summary

The project includes automated unit and integration tests.

Current test execution:

**15 tests passed successfully.**

The tests cover:

- Priority calculation
- Priority labels
- Workload calculation
- Completed task handling
- Deadline conflicts
- Close deadlines
- Completion percentage
- Remaining workload
- Password hashing
- Password verification
- JWT creation
- JWT validation
- Invalid token handling
- Authentication workflow
- Integration workflow

---

# 13. Version Control and CI

The project uses Git for version control and GitHub for repository hosting.

The repository contains a GitHub Actions workflow:

`.github/workflows/ci.yml`

The CI workflow:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Runs the automated pytest test suite.

The CI workflow is triggered on pushes and pull requests to the `master` branch.

---

# 14. Conclusion

The Academic Workload Planner provides a modular solution for managing academic workload.

The application combines authentication, course and task management, priority calculation, workload analysis, conflict detection, scheduling, dependency management and academic analytics.

Automated testing and GitHub Actions CI provide verification of the implemented functionality and support reliable software development practices.