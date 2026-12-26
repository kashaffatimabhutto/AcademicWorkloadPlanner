# Software Testing Specification (STS)

# Academic Workload Planner

**Team Members:**
- Kashaf Fatima — 2412122
- Kashish Ganglani — 2412123
- Mariyam Memon — 2412125

**Course:** CSC3109 – Introduction to Software Engineering  
**Instructor:** Abdul Muqtadar  
**University:** SZABIST University, Larkana

---

# 1. Introduction

## 1.1 Purpose

This Software Testing Specification (STS) defines the testing strategy, test cases, expected results, and test evidence for the **Academic Workload Planner**.

The purpose of testing is to verify that the system satisfies its functional requirements and behaves correctly under valid and invalid inputs.

The testing process focuses on:

- Authentication.
- Password security.
- JWT authentication.
- Course management.
- Task management.
- Priority calculation.
- Workload analysis.
- Conflict detection.
- Task dependencies.
- Schedule generation.
- Progress analytics.
- User data isolation.
- Integration between application components.

---

# 2. Testing Objectives

The main testing objectives are:

1. Verify that individual services work correctly.
2. Verify authentication and authorization behavior.
3. Verify task and course operations.
4. Verify workload calculations.
5. Verify priority calculations.
6. Verify conflict detection.
7. Verify JWT creation and validation.
8. Verify invalid input handling.
9. Verify integration between major application components.
10. Automatically execute tests through GitHub Actions.

---

# 3. Testing Strategy

The project uses multiple levels of testing.

```text
+----------------------------------+
|       System Application         |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
|       Integration Testing        |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
|          Unit Testing            |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
|       Individual Functions       |
+----------------------------------+
```

## 3.1 Unit Testing

Unit testing verifies individual functions independently.

Examples:

- Priority calculation.
- Workload calculation.
- Conflict detection.
- Analytics calculations.
- Password hashing.
- JWT validation.

## 3.2 Integration Testing

Integration testing verifies that multiple components work together.

Examples:

- Registration/login/JWT workflow.
- Password verification and authentication.
- JWT validation.
- Invalid token protection.

## 3.3 Continuous Integration Testing

GitHub Actions automatically executes the test suite whenever code is pushed to the repository or a pull request is created.

---

# 4. Testing Environment

| Component | Value |
|---|---|
| Operating System | Windows |
| Programming Language | Python |
| Python Version | 3.14.10 |
| Testing Framework | pytest |
| Database | SQLite |
| ORM | SQLAlchemy |
| UI Framework | Streamlit |
| CI Platform | GitHub Actions |
| Version Control | Git |

---

# 5. Test Organization

The test files are organized as follows:

```text
tests/
│
├── test_services.py
├── test_auth.py
└── test_integration.py
```

### `test_services.py`

Tests business logic such as:

- Priority.
- Workload.
- Conflicts.
- Analytics.

### `test_auth.py`

Tests:

- Password hashing.
- Password verification.
- JWT creation.
- JWT verification.
- Invalid JWT handling.

### `test_integration.py`

Tests:

- Authentication workflow.
- Password verification.
- JWT workflow.
- Invalid token protection.

---

# 6. Unit Test Cases

## UT-01 — Priority Calculation

**Requirement:** FR-02

**Purpose:** Verify that a task receives a valid priority score.

**Input:**

- Importance = 5
- Estimated effort = 4 hours
- Deadline = approximately 1 day away

**Expected Result:**

The calculated priority score should be greater than zero.

**Status:** PASS

---

## UT-02 — High Priority Label

**Requirement:** FR-02

**Input:**

```text
Priority Score = 20
```

**Expected Result:**

```text
High Priority
```

**Status:** PASS

---

## UT-03 — Medium Priority Label

**Requirement:** FR-02

**Input:**

```text
Priority Score = 14
```

**Expected Result:**

```text
Medium Priority
```

**Status:** PASS

---

## UT-04 — Low Priority Label

**Requirement:** FR-02

**Input:**

```text
Priority Score = 8
```

**Expected Result:**

```text
Low Priority
```

**Status:** PASS

---

## UT-05 — Daily Workload Calculation

**Requirement:** FR-03

**Input:**

```text
Task 1 = 2 hours
Task 2 = 3 hours
```

Both tasks have the same deadline.

**Expected Result:**

```text
Daily Workload = 5 hours
```

**Status:** PASS

---

## UT-06 — Completed Tasks Excluded

**Requirement:** FR-03

**Input:**

```text
Task Status = Completed
Estimated Effort = 4 hours
```

**Expected Result:**

Completed task should not contribute to remaining workload.

**Status:** PASS

---

## UT-07 — Same Deadline Conflict

**Requirement:** FR-04

**Input:**

Two tasks have the same deadline.

```text
Task 1 = 2 hours
Task 2 = 3 hours
```

**Expected Result:**

A deadline conflict should be detected.

```text
Task Count = 2
Total Hours = 5
```

**Status:** PASS

---

## UT-08 — Close Deadline Conflict

**Requirement:** FR-04

**Input:**

```text
Task 1 Deadline = Day 2
Task 2 Deadline = Day 3
```

**Expected Result:**

A close-deadline conflict should be detected.

**Status:** PASS

---

## UT-09 — Completion Percentage

**Requirement:** FR-07

**Input:**

```text
Total Tasks = 2
Completed Tasks = 1
```

**Expected Result:**

```text
Completion = 50%
```

**Status:** PASS

---

## UT-10 — Remaining Workload

**Requirement:** FR-03 / FR-07

**Input:**

```text
Completed Task = 4 hours
Pending Task = 3 hours
```

**Expected Result:**

```text
Remaining Workload = 3 hours
```

**Status:** PASS

---

# 7. Authentication Test Cases

## AT-01 — Password Hashing

**Requirement:** FR-08

**Input:**

```text
Password = test123
```

**Expected Result:**

The stored hash must not be equal to the original password.

**Status:** PASS

---

## AT-02 — Correct Password Verification

**Requirement:** FR-08

**Input:**

```text
Password = test123
```

**Expected Result:**

Password verification returns true.

**Status:** PASS

---

## AT-03 — Wrong Password Verification

**Requirement:** FR-08

**Input:**

```text
Original Password = test123
Entered Password = wrong123
```

**Expected Result:**

Password verification returns false.

**Status:** PASS

---

## AT-04 — JWT Creation and Verification

**Requirement:** FR-09

**Input:**

```text
User ID = 1
```

**Expected Result:**

A valid JWT is created and the correct user ID is recovered after verification.

**Status:** PASS

---

## AT-05 — Invalid JWT

**Requirement:** FR-09

**Input:**

```text
invalid.jwt.token
```

**Expected Result:**

The token is rejected safely.

**Status:** PASS

---

# 8. Integration Test Cases

## IT-01 — Authentication Workflow

**Requirement:** FR-08, FR-09

**Test Flow:**

```text
Password
   ↓
Hash Password
   ↓
Verify Password
   ↓
Create JWT
   ↓
Verify JWT
```

**Expected Result:**

The complete authentication workflow succeeds.

**Status:** PASS

---

## IT-02 — Invalid Password Protection

**Requirement:** FR-08

**Test Flow:**

```text
Correct Password
      ↓
Create Hash
      ↓
Wrong Password
      ↓
Verify
```

**Expected Result:**

Authentication fails for the wrong password.

**Status:** PASS

---

## IT-03 — Invalid Token Protection

**Requirement:** FR-09

**Test Input:**

```text
fake.invalid.token
```

**Expected Result:**

The system rejects the invalid token without crashing.

**Status:** PASS

---

# 9. Test Summary

The current automated test suite contains:

```text
Total Tests = 15
Passed      = 15
Failed      = 0
```

Overall result:

```text
PASS
```

The tests verify important service, authentication, and integration functionality.

---

# 10. Test Execution

Tests are executed from the project root using:

```bash
pytest
```

Expected output:

```text
15 passed
```

The test suite should return an exit code of zero when all tests pass.

---

# 11. Test Result Evidence

The successful local test execution produced:

```text
tests/test_services.py ........
tests/test_auth.py ....
tests/test_integration.py ...

15 passed
```

This confirms that all currently implemented automated tests passed successfully.

---

# 12. GitHub Actions Testing

The project uses GitHub Actions for automated testing.

The CI workflow performs:

```text
Checkout Repository
        ↓
Setup Python
        ↓
Install Dependencies
        ↓
Run pytest
        ↓
Display Test Result
```

The workflow is triggered on:

- Push to `master`.
- Pull requests targeting `master`.

A successful GitHub Actions run provides evidence that the automated test suite passes in a clean CI environment.

---

# 13. Requirements Traceability Matrix

| Requirement | Description | Test Cases |
|---|---|---|
| FR-01 | Course and Task CRUD | Manual/UI testing |
| FR-02 | Priority calculation | UT-01 to UT-04 |
| FR-03 | Workload analysis | UT-05, UT-06, UT-10 |
| FR-04 | Conflict detection | UT-07, UT-08 |
| FR-05 | Schedule generation | Manual/UI testing |
| FR-06 | Task dependencies | Manual/UI testing |
| FR-07 | Progress analytics | UT-09, UT-10 |
| FR-08 | Registration/Login | AT-01, AT-02, AT-03, IT-01, IT-02 |
| FR-09 | JWT authentication | AT-04, AT-05, IT-01, IT-03 |
| FR-10 | Authenticated navigation | Manual/UI testing |
| FR-11 | Logout/session handling | Manual/UI testing |

---

# 14. Non-Functional Testing

## 14.1 Usability

The Streamlit interface provides:

- Sidebar navigation.
- Forms for data entry.
- Clear success messages.
- Error messages.
- Dashboard metrics.

## 14.2 Reliability

Automated tests verify important business and authentication functions.

## 14.3 Maintainability

The modular architecture allows individual services and repositories to be tested separately.

## 14.4 Security

Security testing includes:

- Password hashing verification.
- Wrong password rejection.
- JWT verification.
- Invalid token rejection.
- User-specific data access.

## 14.5 Portability

The application uses Python and SQLite and can run locally on supported systems with the required dependencies installed.

---

# 15. Negative Testing

Negative testing verifies that the system handles invalid inputs safely.

Examples include:

| Test | Invalid Input | Expected Result |
|---|---|---|
| NT-01 | Empty username | Registration rejected |
| NT-02 | Empty password | Registration rejected |
| NT-03 | Password shorter than 6 characters | Registration rejected |
| NT-04 | Duplicate username | Registration rejected |
| NT-05 | Wrong password | Login rejected |
| NT-06 | Invalid JWT | Token rejected |
| NT-07 | Self dependency | Dependency rejected |
| NT-08 | Duplicate dependency | Dependency rejected |

---

# 16. Authentication Security Testing

Authentication testing verifies:

### Password Protection

Passwords are never compared or stored as plain database values.

### Password Hash Verification

Correct passwords are accepted and incorrect passwords are rejected.

### JWT Protection

The system verifies the JWT signature and token validity.

### Invalid Token Handling

Malformed tokens are rejected without causing an application failure.

### Session Protection

Logout clears the authentication-related session state.

---

# 17. Data Isolation Testing

The application is designed to associate user-owned records with a specific user ID.

The isolation test concept is:

```text
User A
  |
  +---- Course A
  +---- Task A

User B
  |
  +---- Course B
  +---- Task B
```

User A should only access User A's records through normal application operations.

Similarly, User B should only access User B's records.

---

# 18. Schedule Testing

Schedule generation is tested through application behavior.

The schedule should:

- Ignore completed tasks.
- Consider task importance.
- Consider deadlines.
- Consider estimated effort.
- Consider daily availability.
- Avoid intentionally exceeding configured daily capacity.
- Report tasks that cannot be scheduled.

Example:

```text
Daily Capacity = 4 hours

Task A = 2 hours
Task B = 2 hours

Scheduled = 4 hours
Remaining Capacity = 0 hours
```

If another task requires additional time, it should not be placed beyond the available capacity for that day.

---

# 19. Dependency Testing

Dependency testing verifies:

- A task cannot depend on itself.
- Tasks must belong to the authenticated user.
- Duplicate dependencies are rejected.

Example:

```text
Task A → Task B
```

is valid when the two tasks belong to the same authenticated user's dataset.

The following is invalid:

```text
Task A → Task A
```

because a task cannot depend on itself.

---

# 20. Regression Testing

Regression testing is performed by running the complete test suite after code changes.

Command:

```bash
pytest
```

A change is considered safe when the existing tests continue to pass.

The CI pipeline also provides automated regression testing after repository changes.

---

# 21. Test Data Strategy

Tests use controlled test data rather than relying on the user's normal application records.

Examples include:

```text
Test User ID = 1
Test Password = test123
Test Task Hours = 2, 3, 4
Test Priority Scores = 8, 14, 20
```

This makes the test results repeatable.

---

# 22. Test Case Status

Current automated test status:

| Category | Tests | Result |
|---|---:|---|
| Service Tests | 8 | PASS |
| Authentication Tests | 4 | PASS |
| Integration Tests | 3 | PASS |
| **Total** | **15** | **PASS** |

---

# 23. Defect Handling

When a test fails, the development process is:

```text
Test Failure
     |
     v
Identify Failed Function
     |
     v
Analyze Error
     |
     v
Fix Implementation
     |
     v
Run Tests Again
     |
     v
All Tests Pass
```

This process reduces the risk of introducing regressions.

---

# 24. Continuous Testing Process

The development workflow is:

```text
Developer
   |
   v
Modify Code
   |
   v
Run pytest Locally
   |
   v
All Tests Pass?
   |
   +---- No ----> Fix Code
   |
   +---- Yes
          |
          v
       git commit
          |
          v
       git push
          |
          v
    GitHub Actions
          |
          v
       pytest
          |
          v
    PASS / FAIL
```

---

# 25. Acceptance Criteria

The system is considered successfully tested when:

- Users can register and log in.
- Passwords are securely hashed.
- Invalid passwords are rejected.
- JWT tokens can be created and validated.
- Invalid JWT tokens are rejected.
- Users can manage courses.
- Users can manage tasks.
- Task priority can be calculated.
- Workload can be analyzed.
- Deadline conflicts can be detected.
- Dependencies can be managed.
- Study schedules can be generated.
- Progress analytics can be displayed.
- User data remains isolated.
- Automated tests pass.
- GitHub Actions successfully executes the test suite.

---

# 26. Final Testing Result

The Academic Workload Planner currently has a successful automated test suite.

```text
========================================
       ACADEMIC WORKLOAD PLANNER
            TEST SUMMARY
========================================

Service Tests       : 8 PASS
Authentication      : 4 PASS
Integration Tests   : 3 PASS
----------------------------------------
Total               : 15 PASS
Failed              : 0
----------------------------------------
Overall Result      : PASS
========================================
```

The successful test results demonstrate that the major implemented service, authentication, and integration components are functioning as expected.

---

# 27. Conclusion

This Software Testing Specification defines the testing approach for the Academic Workload Planner.

Unit testing verifies individual business functions, authentication testing verifies password and JWT security, and integration testing verifies interaction between major components.

The project currently has **15 automated tests**, all of which pass successfully.

GitHub Actions provides continuous automated execution of the test suite, improving reliability and helping detect regressions during development.

The testing process provides evidence that the implemented functionality has been systematically verified against the project's requirements.