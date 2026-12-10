
# KnowForge AI — Testing Strategy

## 1. Introduction

This document defines the testing strategy for KnowForge AI.

Testing will verify that the system meets its functional and non-functional requirements and works reliably under normal usage conditions.

## 2. Testing Objectives

- Verify that all core features work correctly.
- Detect defects early.
- Validate API responses.
- Verify database operations.
- Test role-based access control.
- Verify knowledge approval workflows.
- Evaluate search quality.
- Validate usability and responsiveness.
- Ensure the system works without paid services.

## 3. Testing Levels

### 3.1 Unit Testing

Individual functions and modules will be tested separately.

Examples:

- Password verification.
- Knowledge validation.
- Search query processing.
- Role permission checks.
- Knowledge status transitions.

Suggested tool: Pytest.

### 3.2 Integration Testing

Tests interactions between components.

Examples:

- API and database integration.
- Login and session management.
- Knowledge submission and database storage.
- Approval and search indexing.
- Search API and frontend.

### 3.3 System Testing

The complete application will be tested as one system.

Examples:

- User login.
- Knowledge submission.
- Supervisor approval.
- Search approved knowledge.
- User management.

### 3.4 Acceptance Testing

The team will verify the application against the requirements.

Sample acceptance scenarios:

- A worker submits knowledge.
- A supervisor approves the submission.
- Another worker searches for that knowledge.
- An unauthorized worker attempts to access the review endpoint.
- The system denies unauthorized access.

## 4. Testing Tools

| Tool | Purpose |
|---|---|
| Pytest | Backend unit and integration testing |
| FastAPI TestClient | API testing |
| SQLite | Database testing |
| Browser Developer Tools | Frontend testing |
| Postman or Insomnia | Manual API testing, optional |
| GitHub Issues | Defect tracking |
| GitHub Actions | Optional automated test execution |

All tools should be available without mandatory payment.

## 5. Functional Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TC-01 | Login with valid credentials | Login successful |
| TC-02 | Login with invalid password | Login rejected |
| TC-03 | Access protected page without login | Access denied |
| TC-04 | Submit valid knowledge | Record created |
| TC-05 | Submit empty title | Validation error |
| TC-06 | Save knowledge as draft | Status becomes DRAFT |
| TC-07 | Supervisor views pending records | Pending records displayed |
| TC-08 | Supervisor approves a record | Status becomes APPROVED |
| TC-09 | Supervisor rejects a record | Status becomes REJECTED |
| TC-10 | Worker searches approved knowledge | Relevant results displayed |
| TC-11 | Worker searches unknown keyword | No-results message displayed |
| TC-12 | Worker accesses review endpoint | Access denied |
| TC-13 | Admin creates a user | User created |
| TC-14 | Admin deactivates a user | User cannot log in |
| TC-15 | Logout | Session invalidated |

## 6. Security Test Cases

| Test ID | Scenario | Expected Result |
|---|---|---|
| ST-01 | Access admin API as worker | 403 Forbidden |
| ST-02 | Modify another user's restricted draft | Access denied |
| ST-03 | Send malformed input | Validation error |
| ST-04 | Submit SQL injection payload | No SQL injection |
| ST-05 | Reuse logged-out session | Access denied |
| ST-06 | Read password hash through API | Hash not exposed |
| ST-07 | Approve a non-pending record | Invalid transition rejected |

## 7. Search Testing

Search quality will be evaluated using a manually prepared test dataset.

Example:

| Query | Expected Relevant Record |
|---|---|
| Machine overheating | Machine overheating issue |
| Cooling problem | Cooling system inspection |
| Production defect | Quality control procedure |
| Equipment maintenance | Maintenance checklist |

Evaluation metrics:

### Precision

\[
Precision = \frac{Relevant\ Retrieved}{Total\ Retrieved}
\]

### Recall

\[
Recall = \frac{Relevant\ Retrieved}{Total\ Relevant}
\]

### F1 Score

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
\]

These metrics will help evaluate the search module.

## 8. Performance Testing

The team will measure:

- API response time.
- Search response time.
- Dashboard loading time.
- Database query performance.
- Application behavior with multiple records.

Suggested initial targets for the academic prototype:

| Metric | Proposed Target |
|---|---|
| Normal API response | Under 1 second |
| Basic keyword search | Under 1 second |
| Login response | Under 1 second |
| Dashboard loading | Under 2 seconds |

These are evaluation targets, not guaranteed results.

## 9. Usability Testing

Team members will test the interface from different user roles.

Evaluation points:

- Ease of navigation.
- Ease of submitting knowledge.
- Clarity of review status.
- Search usability.
- Mobile responsiveness.
- Error message clarity.

Feedback should be documented and used to improve the interface.

## 10. AI Testing (Optional)

If the AI module is implemented, evaluate:

- Retrieval relevance.
- Answer correctness.
- Source correctness.
- Unsupported claims.
- Response time.

Use a fixed set of manually verified questions and approved knowledge records.

Do not claim that AI is accurate based on a few successful demonstrations.

## 11. Defect Management

Every discovered defect should be recorded with:

- Issue title.
- Description.
- Steps to reproduce.
- Expected behavior.
- Actual behavior.
- Severity.
- Assigned team member.
- Status.

Suggested severity levels:

- Critical.
- High.
- Medium.
- Low.

## 12. Regression Testing

After fixing a defect or adding a feature, previously working functionality must be tested again.

Important regression areas:

- Authentication.
- Knowledge submission.
- Approval workflow.
- Search.
- Role permissions.
- Database integrity.

## 13. Test Completion Criteria

Testing can be considered complete when:

1. All critical functional test cases pass.
2. No unresolved critical security defect remains.
3. Core workflows work correctly.
4. Search results meet the team's documented evaluation target.
5. Major UI defects are resolved.
6. The application can be installed and demonstrated from documented instructions.

## 14. Test Documentation

The team should maintain:

- Test case document.
- Test execution results.
- Screenshots of important test cases.
- Defect list.
- Regression test results.
- Final testing summary.

All test results must reflect actual execution.
