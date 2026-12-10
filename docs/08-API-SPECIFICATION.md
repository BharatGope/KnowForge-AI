
# KnowForge AI — API Specification

## 1. Introduction

This document defines the REST API endpoints required by KnowForge AI.

The backend will be developed using Python and FastAPI.

All API endpoints will use JSON unless otherwise specified.

Base URL during local development:

`http://127.0.0.1:8000/api`

## 2. API Standards

- HTTP methods: GET, POST, PUT, PATCH, DELETE.
- Data format: JSON.
- Authentication: Authenticated session.
- Authorization: Role-based access control.
- Response format: JSON.
- Error handling: Standard HTTP status codes.
- API documentation: FastAPI Swagger UI.

Swagger UI:

`http://127.0.0.1:8000/docs`

## 3. Authentication APIs

### POST /auth/login

Authenticates a registered user.

Request:

```json
{
  "username": "worker01",
  "password": "example-password"
}
```

Success response:

```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "name": "Sample Worker",
    "username": "worker01",
    "role": "WORKER"
  }
}
```

The server should establish a secure session using an HttpOnly cookie.

### POST /auth/logout

Logs out the current user and invalidates their session.

### GET /auth/me

Returns the currently authenticated user's information.

## 4. User Management APIs

These endpoints are restricted to ADMIN users.

### GET /users

Returns the list of users.

### POST /users

Creates a user account.

Request:

```json
{
  "name": "Sample Worker",
  "username": "worker02",
  "password": "temporary-password",
  "role": "WORKER"
}
```

### GET /users/{user_id}

Returns details of a specific user.

### PATCH /users/{user_id}

Updates user details or role.

### PATCH /users/{user_id}/status

Activates or deactivates an account.

## 5. Knowledge Management APIs

### POST /knowledge

Creates a knowledge record.

Request:

```json
{
  "title": "Machine overheating issue",
  "description": "The machine overheats during extended operation.",
  "category_id": 1,
  "machine_id": 1,
  "procedure_steps": [
    "Stop the machine following the approved shutdown procedure.",
    "Inspect the cooling system.",
    "Report the issue to the maintenance supervisor."
  ],
  "tags": [
    "maintenance",
    "overheating"
  ]
}
```

Expected response:

```json
{
  "message": "Knowledge submitted successfully",
  "knowledge_id": 101,
  "status": "PENDING"
}
```

### GET /knowledge

Returns knowledge records accessible to the current user.

Access rules:

- Workers and technicians: Approved records and their own drafts or submissions.
- Supervisors: Approved records and pending review records.
- Admins: All records.

### GET /knowledge/{knowledge_id}

Returns the details of a knowledge record after checking permissions.

### PUT /knowledge/{knowledge_id}

Updates an editable knowledge record.

A submitted record should not be silently modified after approval. Changes to approved knowledge must go through a controlled review process.

### DELETE /knowledge/{knowledge_id}

Deletes a permitted draft or other eligible record.

Approved knowledge should normally be archived instead of permanently deleted.

### PATCH /knowledge/{knowledge_id}/archive

Archives an approved record. Restricted to authorized users.

## 6. Review APIs

These endpoints are restricted to SUPERVISOR and ADMIN roles.

### GET /review/pending

Returns pending knowledge submissions.

### POST /review/{knowledge_id}/approve

Approves a pending knowledge record.

Request:

```json
{
  "comments": "Reviewed and approved."
}
```

### POST /review/{knowledge_id}/reject

Rejects a pending knowledge record.

Request:

```json
{
  "comments": "Please provide clearer troubleshooting steps."
}
```

### POST /review/{knowledge_id}/return

Returns a submission for correction.

Request:

```json
{
  "comments": "Please add the machine identification details."
}
```

Every review action must create a review history entry.

## 7. Search APIs

### GET /search

Searches approved knowledge records.

Example:

`GET /api/search?q=machine%20overheating`

Optional query parameters:

- `q`: Search keyword.
- `category_id`: Filter by category.
- `machine_id`: Filter by machine.
- `limit`: Maximum number of results.
- `offset`: Pagination offset.

Example response:

```json
{
  "query": "machine overheating",
  "total": 1,
  "results": [
    {
      "id": 101,
      "title": "Machine overheating issue",
      "description": "The machine overheats during extended operation.",
      "category": "Machine Maintenance",
      "status": "APPROVED"
    }
  ]
}
```

## 8. Category APIs

### GET /categories

Returns all categories.

### POST /categories

Creates a category. ADMIN only.

### PUT /categories/{category_id}

Updates a category. ADMIN only.

### DELETE /categories/{category_id}

Deletes an unused category. ADMIN only.

## 9. Machine APIs

### GET /machines

Returns machine records.

### POST /machines

Creates a machine record. ADMIN only.

### PUT /machines/{machine_id}

Updates machine information. ADMIN only.

### DELETE /machines/{machine_id}

Deletes an unused machine record. ADMIN only.

## 10. Dashboard APIs

### GET /dashboard/summary

Returns role-appropriate dashboard statistics.

Possible response:

```json
{
  "total_knowledge": 120,
  "pending_knowledge": 12,
  "approved_knowledge": 95,
  "rejected_knowledge": 13
}
```

These values are examples only.

## 11. Optional AI APIs

These endpoints are planned for a later phase.

### POST /ai/ask

Accepts a question and retrieves relevant approved knowledge.

Request:

```json
{
  "question": "What should I check if a machine overheats?"
}
```

Expected response:

```json
{
  "answer": "Relevant guidance based on approved knowledge.",
  "sources": [
    {
      "knowledge_id": 101,
      "title": "Machine overheating issue"
    }
  ],
  "grounded": true
}
```

If relevant evidence is unavailable, the system must clearly say that it cannot find sufficient approved information.

### POST /ai/generate-sop

Generates a draft SOP from selected approved knowledge.

Generated content must remain a draft until reviewed by an authorized supervisor.

## 12. Standard Error Responses

### 400 Bad Request

Invalid request data.

### 401 Unauthorized

User is not authenticated.

### 403 Forbidden

User does not have permission.

### 404 Not Found

Requested resource does not exist.

### 409 Conflict

Duplicate or conflicting resource.

### 422 Unprocessable Entity

Input validation failed.

### 500 Internal Server Error

Unexpected server error.

Example:

```json
{
  "detail": "You do not have permission to perform this action."
}
```

## 13. API Security Requirements

- Validate every incoming request.
- Never expose password hashes.
- Use secure password hashing.
- Protect authenticated routes.
- Enforce permissions on the backend.
- Prevent unauthorized knowledge access.
- Avoid storing secrets in source code.
- Use HTTPS when deployed beyond localhost.
- Use CSRF protection if cookie-based authentication is used.

## 14. API Development Priority

| Priority | API Group |
|---|---|
| 1 | Authentication |
| 2 | Knowledge Management |
| 3 | Review |
| 4 | Search |
| 5 | Categories and Machines |
| 6 | Dashboard |
| 7 | Optional AI |

The API implementation should follow the MVP development roadmap.
