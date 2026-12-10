# KnowForge AI — Software Requirements Specification

**Version:** 1.0  
**Status:** Proposed

## 1. Introduction

### 1.1 Purpose

This document specifies the functional and non-functional requirements of KnowForge AI.

It defines the expected system behavior, user roles, interfaces, constraints, and acceptance conditions.

### 1.2 Scope

KnowForge AI is a web-based industrial knowledge management system.

It will allow users to:
- Capture industrial knowledge.
- Organize information.
- Review and approve submissions.
- Store approved knowledge.
- Search existing knowledge.
- Ask questions using an AI assistant.
- Generate draft SOPs and troubleshooting guides.

### 1.3 Intended Audience

- Project developers.
- Project guide.
- Software testers.
- Academic evaluators.
- Future maintainers.

## 2. Overall Description

### 2.1 Product Perspective

KnowForge AI will operate as a standalone web application.

The system will contain:

1. Frontend interface.
2. Backend API.
3. Authentication module.
4. Knowledge management module.
5. Review and approval module.
6. Database.
7. Search and retrieval module.
8. Optional AI processing module.

### 2.2 User Classes

| User | Description |
|---|---|
| Admin | Manages the application and user accounts |
| Supervisor | Reviews and approves knowledge |
| Worker | Captures and searches knowledge |

### 2.3 Operating Environment

| Component | Requirement |
|---|---|
| Operating System | Windows / Linux |
| Frontend | Modern web browser |
| Backend | Python |
| Framework | FastAPI |
| Database | SQLite |
| Search | SQLite FTS5 |
| Programming Languages | Python, JavaScript, HTML, CSS |
| Testing | pytest |
| Optional AI | Locally running compatible LLM |

## 3. Functional Requirements

### FR-01: Authentication

The system shall allow registered users to authenticate.

Expected behavior:
- Accept username and password.
- Validate credentials.
- Create an authenticated session.
- Reject invalid credentials.
- Allow logout.

### FR-02: Role Management

The system shall support three roles:

- Admin
- Supervisor
- Worker

Each role shall have appropriate permissions.

### FR-03: Knowledge Creation

The system shall allow authenticated users to create knowledge records.

Required information:
- Title.
- Category.
- Machine/process.
- Problem description.
- Procedure or solution information where applicable.

### FR-04: Knowledge Editing

Users shall be able to edit their own Draft or Changes Requested records.

### FR-05: Knowledge Submission

Users shall be able to submit completed knowledge records for review.

### FR-06: Knowledge Review

Supervisors shall be able to inspect pending submissions.

### FR-07: Knowledge Approval

Authorized supervisors shall be able to approve valid submissions.

### FR-08: Knowledge Rejection

Supervisors shall be able to reject invalid or unsuitable submissions with a comment.

### FR-09: Knowledge Storage

The system shall store knowledge records persistently.

### FR-10: Knowledge Search

The system shall allow users to search approved knowledge.

### FR-11: Knowledge Filtering

Users shall be able to filter knowledge by:
- Machine.
- Category.
- Tags.
- Record type.

### FR-12: AI-Assisted Structuring

The system should optionally convert raw text into structured knowledge fields.

### FR-13: AI Retrieval

The system should retrieve relevant knowledge records and generate evidence-supported answers.

### FR-14: SOP Generation

The system may generate draft SOPs from approved knowledge.

### FR-15: Dashboard

The system should display relevant knowledge statistics.

## 4. Non-Functional Requirements

### 4.1 Performance

- Search should normally finish within two seconds for the defined test dataset of 5,000 records.
- The system should avoid unnecessary AI inference.
- Large lists should use pagination.

### 4.2 Security

- Passwords must be hashed.
- User roles must be checked on the backend.
- Sensitive configuration must not be committed to GitHub.
- Database queries must use parameterized statements.

### 4.3 Reliability

- Knowledge records must persist after application restart.
- Database operations must use transactions where necessary.
- The system must handle invalid inputs safely.

### 4.4 Usability

- Simple interface.
- Clear navigation.
- Understandable error messages.
- Consistent form design.

### 4.5 Maintainability

- Modular code.
- Documented APIs.
- Automated tests.
- Consistent naming conventions.

### 4.6 Portability

The application should be executable on a standard Windows or Linux computer with the documented dependencies installed.

## 5. External Interface Requirements

### 5.1 User Interface

The application shall provide:

- Login page.
- Dashboard.
- Knowledge capture form.
- Knowledge repository.
- Review dashboard.
- Search interface.
- Assistant interface.
- Admin interface.

### 5.2 Software Interface

The frontend shall communicate with the backend through HTTP APIs.

The backend shall communicate with SQLite.

Optional AI components shall communicate through a replaceable adapter.

### 5.3 Hardware Interface

No special hardware is mandatory.

A microphone may be used for optional voice capture.

## 6. Data Requirements

The system shall maintain:

- User information.
- User roles.
- Machine information.
- Categories.
- Knowledge records.
- Review records.
- Audit records.
- Search index.

## 7. Business Rules

1. Only authenticated users can access protected features.
2. Only authorized users can approve knowledge.
3. AI-generated information is never automatically approved.
4. Only approved knowledge is available to general search.
5. Rejection and change requests require reviewer comments.
6. Every review decision must be traceable.
7. Source information must be preserved.
8. The assistant must not fabricate missing operational procedures.

## 8. Acceptance Conditions

The application will satisfy the SRS when:
- All Must requirements are implemented.
- User permissions work correctly.
- Knowledge can be captured and approved.
- Approved records can be retrieved.
- Data remains persistent.
- Required tests pass.
- The application runs locally using documented instructions.