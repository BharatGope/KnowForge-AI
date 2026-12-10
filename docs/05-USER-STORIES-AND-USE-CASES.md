
# KnowForge AI — User Stories and Use Cases

## 1. Purpose

This document describes how different users interact with KnowForge AI. It defines user stories, use cases, actors, and expected system behavior.

## 2. User Roles

| Role | Description |
|---|---|
| Admin | Manages users, roles, and system configuration. |
| Supervisor | Reviews, approves, rejects, and manages submitted knowledge. |
| Worker / Operator | Captures operational knowledge and searches approved information. |
| Technician | Records maintenance knowledge and retrieves troubleshooting information. |

A single person may perform multiple responsibilities in a small organization, but the system should maintain role-based permissions.

## 3. User Stories

### 3.1 Worker / Operator

- As a worker, I want to submit operational knowledge so that my experience is not lost.
- As a worker, I want to add a title, description, category, and machine name to my submission.
- As a worker, I want to save incomplete knowledge as a draft.
- As a worker, I want to see the status of my submissions.
- As a worker, I want to search approved knowledge so that I can find relevant information quickly.

### 3.2 Technician

- As a technician, I want to document common machine problems and their solutions.
- As a technician, I want to record troubleshooting steps.
- As a technician, I want to search maintenance records by machine or keyword.
- As a technician, I want to access previously approved maintenance knowledge.

### 3.3 Supervisor

- As a supervisor, I want to view pending submissions.
- As a supervisor, I want to review submitted information before it becomes available to everyone.
- As a supervisor, I want to approve or reject knowledge.
- As a supervisor, I want to provide feedback when rejecting a submission.
- As a supervisor, I want to edit a submission before approving it.
- As a supervisor, I want to view previously approved knowledge.

### 3.4 Administrator

- As an administrator, I want to create and manage user accounts.
- As an administrator, I want to assign roles.
- As an administrator, I want to manage knowledge categories and machine records.
- As an administrator, I want to monitor basic system activity.

## 4. Use Cases

### UC-01: User Login

**Actor:** All registered users.

**Preconditions:**
- The user has an account.
- The system is available.

**Main Flow:**
1. User opens KnowForge AI.
2. User enters username and password.
3. System validates the credentials.
4. System creates an authenticated session.
5. User is redirected to the appropriate dashboard.

**Alternative Flow:**
- Invalid credentials: Display an error message.
- Inactive account: Deny access.

**Postcondition:** User is authenticated.

### UC-02: Submit Knowledge

**Actor:** Worker / Technician.

**Preconditions:**
- User is logged in.

**Main Flow:**
1. User opens the knowledge submission page.
2. User enters a title.
3. User enters a description.
4. User selects a category.
5. User optionally adds a machine name and tags.
6. User submits the record.
7. System validates and stores the record.
8. Record receives the status `PENDING`.

**Alternative Flow:**
- Missing required fields: Display validation errors.
- User saves as draft: Record receives the status `DRAFT`.

**Postcondition:** Knowledge is stored for review or saved as a draft.

### UC-03: Review Knowledge

**Actor:** Supervisor.

**Preconditions:**
- Supervisor is logged in.
- At least one pending submission exists.

**Main Flow:**
1. Supervisor opens the review dashboard.
2. System displays pending submissions.
3. Supervisor selects a submission.
4. System displays its details.
5. Supervisor checks accuracy and completeness.
6. Supervisor approves or rejects the submission.
7. System records the decision and reviewer information.

**Alternative Flow:**
- Supervisor requests corrections: Submission is returned to its author with feedback.

**Postcondition:** Submission status is updated.

### UC-04: Search Knowledge

**Actor:** All authorized users.

**Preconditions:**
- User is logged in.
- Approved knowledge exists.

**Main Flow:**
1. User enters a keyword or question.
2. System searches approved knowledge.
3. System ranks matching records.
4. System displays relevant results.
5. User opens a result to view details.

**Alternative Flow:**
- No results: Display a helpful no-results message.

**Postcondition:** User can access relevant approved knowledge.

### UC-05: View Knowledge Details

**Actor:** All authorized users.

**Main Flow:**
1. User selects a search result.
2. System retrieves the record.
3. System checks access permissions.
4. System displays the title, description, category, machine, tags, and approval information.

**Postcondition:** User views an authorized knowledge record.

### UC-06: Manage Users

**Actor:** Administrator.

**Main Flow:**
1. Admin opens user management.
2. Admin views existing users.
3. Admin creates, edits, deactivates, or changes the role of a user.
4. System validates and saves changes.

**Postcondition:** User information is updated.

## 5. Knowledge Lifecycle

Every knowledge record follows this lifecycle:

`DRAFT → PENDING → APPROVED`

Alternative transitions:

- `PENDING → REJECTED`
- `PENDING → DRAFT` when returned for correction.
- `APPROVED → ARCHIVED` when no longer relevant.

Only approved knowledge should appear in general search results.

## 6. Acceptance Criteria

| Feature | Acceptance Criteria |
|---|---|
| Login | Valid users can log in; invalid credentials are rejected. |
| Submission | Users can submit valid knowledge records. |
| Draft | Users can save incomplete work as drafts. |
| Review | Supervisors can approve or reject pending records. |
| Search | Users can search approved knowledge. |
| Permissions | Users cannot access restricted functions. |
| User Management | Admins can manage user accounts and roles. |

## 7. Future Use Cases

The following are not required for the initial MVP:

- Voice-based knowledge capture.
- Multilingual speech recognition.
- AI-generated SOP drafts.
- Conversational AI assistant.
- Image and document-based knowledge extraction.
- Advanced analytics.
