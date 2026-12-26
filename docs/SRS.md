# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

# Academic Workload Planner

**Course:** CSC3109 – Introduction to Software Engineering  
**University:** SZABIST University Larkana  
**Instructor:** Abdul Muqtadar  

## Team Members

| Name | Roll Number |
|---|---|
| Kashaf Fatima | 2412122 |
| Kashish Ganglani | 2412123 |
| Mariyam Memon | 2412125 |

---

# 1. Introduction

## 1.1 Purpose

The purpose of the Academic Workload Planner is to provide students with a structured system for managing their academic workload.

The system allows students to manage courses, assignments, quizzes, examinations, projects and other academic tasks. It helps students prioritize their work, analyze workload, detect deadline conflicts, generate study schedules and monitor academic progress.

## 1.2 Problem Statement

Students often manage assignments, quizzes, examinations, projects and presentations across several courses. Simply recording tasks does not help students decide what to work on first, determine whether their workload is realistic, or identify deadline conflicts.

The Academic Workload Planner addresses these problems by providing task management, priority calculation, workload analysis, conflict detection, scheduling and progress analytics.

## 1.3 Project Objectives

The main objectives are:

- Manage multiple student accounts.
- Allow users to create and manage courses.
- Allow users to create and manage academic tasks.
- Store task deadlines, importance and estimated effort.
- Calculate task priorities.
- Analyze daily workload.
- Compare workload with available study hours.
- Detect deadline and workload conflicts.
- Manage task dependencies.
- Generate a suggested study schedule.
- Display academic progress analytics.
- Provide secure authentication using password hashing and JWT.
- Maintain user data isolation.
- Provide automated unit and integration testing.
- Use Git and GitHub for version control.
- Use GitHub Actions for Continuous Integration.

---

# 2. Scope

## 2.1 In-Scope

The system includes:

- Multi-user academic workload planning.
- Local execution on a student's computer.
- SQLite relational database.
- User registration and login.
- JWT authentication and authorization.
- Course management.
- Task management.
- Task deadlines.
- Estimated task effort.
- Task importance.
- Task status.
- Task dependencies.
- Daily study availability.
- Priority calculation.
- Workload analysis.
- Deadline conflict detection.
- Schedule generation.
- Progress analytics.
- Automated testing.
- GitHub repository.
- GitHub Actions CI workflow.

## 2.2 Out-of-Scope

The following are outside the scope:

- Cloud deployment.
- Third-party API integration.
- Advanced AI/ML models.
- Mobile application.
- Fully polished commercial product.
- Production CI/CD deployment pipeline.

---

# 3. Stakeholders

## 3.1 Students

Students are the primary users of the system.

They can:

- Register an account.
- Login and logout.
- Create courses.
- Create academic tasks.
- Set task deadlines.
- Set task importance.
- Estimate task effort.
- Set task status.
- Define dependencies.
- Define daily availability.
- Analyze workload.
- Generate schedules.
- View progress analytics.

## 3.2 Development Team

The development team is responsible for:

- Requirements analysis.
- System design.
- Implementation.
- Testing.
- Documentation.
- Git/GitHub version control.
- Continuous Integration.

## 3.3 Instructor

The instructor evaluates the project according to the provided software engineering requirements.

---

# 4. User and Data Requirements

## 4.1 User-Provided Data

The user can enter:

### Courses

- Course name.
- Course code.

### Tasks

- Task title.
- Course.
- Deadline.
- Importance from 1–5.
- Estimated effort in hours.
- Status.

### Dependencies

- Prerequisite relationships between tasks.

### Availability

- Available study hours for each day.

## 4.2 System-Derived Data

The system calculates:

- Task priority scores.
- Task ordering.
- Daily workload.
- Workload warnings.
- Deadline conflicts.
- Capacity conflicts.
- Suggested schedules.
- Completion percentage.
- Overdue tasks.
- Remaining workload.

---

# 5. Demonstration Dataset

For demonstration purposes, the application should provide realistic sample data.

The demonstration dataset contains:

- Two demo users.
- Each user has 6–7 courses.
- Each course contains 8–12 sample tasks.
- Tasks contain realistic deadlines, importance and estimated effort.

The application must also allow users to enter their own data.

Automated tests must use isolated test data and must not damage the demonstration database.

---

# 6. Functional Requirements

## FR-01: Task and Course Management

The system shall allow users to create, view, update and delete courses and academic tasks.

Each task shall contain at minimum:

- Title.
- Course.
- Deadline.
- Importance.
- Estimated effort.
- Status.

## FR-02: Smart Priority Management

The system shall calculate a priority score using:

- Urgency.
- Importance.
- Estimated effort.

The priority model uses:

**U = Urgency**

**I = Importance**

**E = Estimated Effort**

The resulting score shall be used to classify and order tasks according to their importance.

## FR-03: Workload Analysis

The system shall calculate total estimated work for a selected day or period.

The calculated workload shall be compared with the user's available study hours.

The system shall identify periods where planned workload exceeds available capacity.

## FR-04: Deadline and Conflict Detection

The system shall identify planning problems including:

- Overloaded days.
- Multiple tasks with close deadlines.
- Insufficient preparation time.
- Dependency-related deadline problems.

The system shall clearly communicate detected conflicts to the user.

## FR-05: Study Schedule Generation

The system shall generate a suggested study schedule using a documented heuristic.

The schedule shall consider:

- Deadlines.
- Priority.
- Remaining estimated effort.
- Task dependencies.
- Daily study capacity.

The schedule shall never allocate more hours to a day than the configured capacity.

Tasks that cannot be scheduled shall be reported instead of silently being ignored.

## FR-06: Task Dependencies

The system shall allow users to create prerequisite relationships between tasks.

A dependent task shall not be allowed to become completed while its prerequisite tasks remain incomplete.

The system shall reject:

- Self-dependencies.
- Duplicate dependency relationships.
- Circular dependency relationships where dependency chains are supported.

## FR-07: Progress Analytics

The system shall display calculated academic progress indicators including:

- Total tasks.
- Completed tasks.
- Pending tasks.
- In-progress tasks.
- Overdue tasks.
- Remaining workload.
- Completion percentage.

All values shall be calculated from application data.

## FR-08: Account Registration and Login

The system shall allow users to register and authenticate using valid credentials.

The system shall:

- Validate username and password.
- Prevent duplicate usernames.
- Hash passwords securely.
- Never store plaintext passwords.
- Reject invalid login credentials.

## FR-09: JWT Authentication

After successful login, the system shall issue a signed JWT.

The JWT shall contain documented claims including:

- User ID / subject.
- Issue time.
- Expiration time.

The system shall validate:

- JWT signature.
- Token expiration.
- Token structure.

The system shall safely reject:

- Missing tokens.
- Malformed tokens.
- Expired tokens.
- Invalid tokens.
- Invalid signatures.

## FR-10: Streamlit Dashboards

The system shall provide Streamlit pages/views for:

- Authentication.
- Dashboard.
- Courses.
- Tasks.
- Availability.
- Workload.
- Schedule.
- Dependencies.
- Conflicts.
- Analytics.

Authenticated users shall only access their own data.

## FR-11: Logout and Session Handling

The system shall provide a logout function.

Logout shall:

- Clear the locally held authentication state.
- Clear the locally stored token.
- Return the user to the authentication page.

The system shall define token expiry and re-authentication behavior.

---

# 7. Non-Functional Requirements

## NFR-01: Usability

The core workflows should be understandable and usable without specialist knowledge.

## NFR-02: Maintainability

The application shall separate:

- Presentation logic.
- Business logic.
- Data-access logic.

## NFR-03: Modularity

Major functionality shall be logically separated into modules.

Examples include:

- Authentication.
- Priority calculation.
- Workload analysis.
- Dependency management.
- Scheduling.
- Analytics.

## NFR-04: Reliability

The system shall validate input and safely handle:

- Missing data.
- Invalid data.
- Boundary values.
- Conflicting data.

## NFR-05: Data Integrity

The system shall preserve valid relationships between:

- Users.
- Courses.
- Tasks.
- Dependencies.
- Availability records.

## NFR-06: Portability

The project shall provide instructions for running the application on a clean development environment.

## NFR-07: Traceability

Requirements shall be traceable to:

- Design modules.
- Implementation modules.
- Test cases.

## NFR-08: Privacy

The system shall prevent one user from accessing another user's:

- Courses.
- Tasks.
- Dependencies.
- Availability.
- Workload.
- Analytics.

---

# 8. System Architecture

The application follows a layered architecture.

## 8.1 Presentation Layer

Implemented using Streamlit.

Responsibilities:

- Login and registration.
- Dashboard.
- Course pages.
- Task pages.
- Availability page.
- Workload page.
- Schedule page.
- Dependency page.
- Conflict page.
- Analytics page.

## 8.2 Authentication and Authorization Layer

Responsibilities:

- Password hashing.
- Credential verification.
- JWT creation.
- JWT validation.
- User authentication.
- User authorization.
- Ownership validation.

## 8.3 Business Logic Layer

Services handle:

- User management.
- Course management.
- Task management.
- Priority calculation.
- Workload analysis.
- Conflict detection.
- Dependency management.
- Schedule generation.
- Analytics.

## 8.4 Data Access Layer

Repositories handle:

- Database queries.
- Data insertion.
- Data updates.
- Data deletion.
- User ownership filtering.

## 8.5 Database

SQLite is used as the local relational database.

Main entities include:

- User.
- Course.
- Task.
- Availability.
- Task Dependency.

---

# 9. User Stories

## US-01: Registration

As a student, I want to create an account so that I can manage my academic workload privately.

## US-02: Login

As a student, I want to login securely so that I can access my academic information.

## US-03: Course Management

As a student, I want to add and manage courses so that my academic subjects are organized.

## US-04: Task Management

As a student, I want to add assignments and other academic tasks so that I can track my work.

## US-05: Priority

As a student, I want tasks to be prioritized so that I know what to work on first.

## US-06: Workload

As a student, I want to compare my workload with available study time so that I can identify overloaded days.

## US-07: Conflict Detection

As a student, I want deadline conflicts to be detected so that I can plan ahead.

## US-08: Dependencies

As a student, I want to define prerequisite tasks so that dependent work is completed in the correct order.

## US-09: Schedule

As a student, I want the system to generate a study schedule so that my available time is used effectively.

## US-10: Analytics

As a student, I want progress analytics so that I can monitor my academic performance.

## US-11: Logout

As a student, I want to logout so that my account remains protected.

---

# 10. Assumptions

The following assumptions are made:

1. The user has a computer capable of running Python.
2. The user can install the required Python packages.
3. The application is executed locally.
4. Users provide accurate task and availability information.
5. The SQLite database is accessible to the application.
6. Users maintain their own account credentials securely.
7. Internet access is not required for normal application execution.
8. GitHub is used for source-code management and CI evidence.

---

# 11. Constraints

The system has the following constraints:

- The application uses Python.
- Streamlit is used for the user interface.
- SQLite is used for local persistence.
- JWT is used for authentication.
- The application runs locally.
- No cloud deployment is required.
- No third-party APIs are required.
- No advanced AI/ML functionality is required.
- Automated testing must be implemented.
- GitHub Actions must execute the automated tests.

---

# 12. Security Requirements

The system shall:

1. Hash passwords before storing them.
2. Never store plaintext passwords.
3. Generate signed JWT tokens after successful authentication.
4. Include user identification in JWT claims.
5. Include token expiration.
6. Validate JWT signatures.
7. Reject expired tokens.
8. Reject malformed tokens.
9. Reject invalid tokens.
10. Enforce ownership of user resources.
11. Prevent users from accessing another user's data.
12. Clear authentication state during logout.

---

# 13. Data Isolation Requirements

Each user's data shall be isolated.

For example:

- User A can access User A's courses.
- User A can access User A's tasks.
- User A cannot access User B's courses.
- User A cannot modify User B's tasks.
- User A cannot delete User B's tasks.
- User A cannot view User B's analytics.

All relevant database queries shall apply user ownership filtering.

---

# 14. Testing Requirements

The application shall include automated unit and integration tests.

## 14.1 Unit Testing

Unit tests shall cover:

- Priority calculation.
- Priority labels.
- Workload calculation.
- Capacity checking.
- Conflict detection.
- Dependency validation.
- Schedule generation.
- Password hashing.
- Password verification.
- JWT creation.
- JWT validation.
- Authorization.

## 14.2 Integration Testing

Integration tests shall cover:

- User registration.
- Login.
- JWT generation.
- Protected workflow.
- User data isolation.
- Invalid token handling.
- Persistence.
- Dependency workflows.
- Schedule generation.

## 14.3 Negative Testing

Negative tests shall include:

- Wrong password.
- Invalid username.
- Duplicate username.
- Invalid JWT.
- Expired JWT.
- Missing token.
- Tampered token.
- Invalid task values.
- Invalid dependency.
- Self-dependency.
- Circular dependency where supported.
- Workload exceeding capacity.

---

# 15. Continuous Integration

The project shall use GitHub Actions.

The CI workflow shall:

1. Run when code is pushed.
2. Run for pull requests.
3. Checkout the repository.
4. Install Python.
5. Install project dependencies.
6. Run automated tests.
7. Report test success or failure.

The CI environment shall use an isolated test configuration.

The JWT secret used in CI shall be a test-only value and shall not be a real production secret committed to the repository.

---

# 16. Acceptance Criteria

The project shall be considered successful when:

### AC-01
A user can register and login successfully.

### AC-02
Passwords are stored as hashes and not plaintext.

### AC-03
A valid JWT is generated after successful login.

### AC-04
Invalid JWT tokens are rejected.

### AC-05
Users can create, update, view and delete courses.

### AC-06
Users can create and manage academic tasks.

### AC-07
Tasks contain deadline, importance, estimated effort and status.

### AC-08
The system calculates task priorities.

### AC-09
The system calculates workload.

### AC-10
The system detects workload and deadline conflicts.

### AC-11
The system supports task dependencies.

### AC-12
The system generates a schedule without exceeding daily capacity.

### AC-13
The system reports tasks that cannot be scheduled.

### AC-14
The system displays progress analytics.

### AC-15
One user cannot access another user's data.

### AC-16
Logout clears authentication/session state.

### AC-17
Automated tests execute successfully.

### AC-18
GitHub Actions successfully runs the test suite.

### AC-19
The repository contains SRS, SDS, STS and implementation code.

### AC-20
The application includes realistic demonstration data.

---

# 17. Requirements Traceability Summary

| Requirement | Main Module | Test Area |
|---|---|---|
| FR-01 | Course/Task Services | Course/Task Tests |
| FR-02 | Priority Service | Priority Tests |
| FR-03 | Workload Service | Workload Tests |
| FR-04 | Conflict Service | Conflict Tests |
| FR-05 | Schedule Service | Schedule Tests |
| FR-06 | Dependency Service | Dependency Tests |
| FR-07 | Analytics Service | Analytics Tests |
| FR-08 | User/Auth Service | Authentication Tests |
| FR-09 | Auth Service | JWT Tests |
| FR-10 | Streamlit Pages | Integration Tests |
| FR-11 | App Session | Authentication Tests |

---

# 18. Conclusion

The Academic Workload Planner is designed as a modular, secure and maintainable academic planning system.

The application provides students with tools to manage courses and tasks, calculate priorities, analyze workload, identify conflicts, manage dependencies, generate study schedules and monitor progress.

The project follows software engineering principles through:

- Formal requirements.
- Layered architecture.
- Modular implementation.
- Automated testing.
- Git version control.
- GitHub repository management.
- GitHub Actions Continuous Integration.

The final system is intended to provide students with a practical solution for organizing and planning their academic workload while demonstrating proper software engineering practices.