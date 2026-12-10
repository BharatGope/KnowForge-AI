
# KnowForge AI — System Architecture

## 1. Introduction

This document describes the high-level architecture of KnowForge AI, including its major components, interactions, technologies, and data flow.

The architecture prioritizes simplicity, maintainability, zero mandatory infrastructure costs, and suitability for a four-member academic development team.

## 2. Architectural Approach

KnowForge AI will use a **Modular Monolithic Architecture**.

All major modules will exist inside one backend application but will remain logically separated.

This approach avoids the operational complexity of microservices while keeping the codebase organized.

## 3. High-Level Architecture

```mermaid
flowchart TD
    A[Users] --> B[Web Browser]
    B --> C[Frontend]
    C --> D[FastAPI Backend]

    D --> E[Authentication Module]
    D --> F[Knowledge Management Module]
    D --> G[Approval Module]
    D --> H[Search Module]
    D --> I[AI / RAG Module]

    E --> J[(SQLite Database)]
    F --> J
    G --> J
    H --> K[SQLite FTS5]
    K --> J
    I --> H
    I --> J
```

## 4. Main Components

### 4.1 Frontend

**Technology:** HTML, CSS, JavaScript.

Responsibilities:

- Display login and registration interfaces.
- Provide role-based dashboards.
- Allow users to submit knowledge.
- Display pending submissions.
- Provide search functionality.
- Display knowledge details.
- Show AI-generated responses when the optional AI module is enabled.

### 4.2 Backend

**Technology:** Python and FastAPI.

Responsibilities:

- Handle HTTP requests.
- Authenticate users.
- Enforce role-based authorization.
- Validate submitted information.
- Manage knowledge records.
- Process approval workflows.
- Execute search queries.
- Coordinate optional AI functionality.

### 4.3 Database

**Technology:** SQLite.

Responsibilities:

- Store user information.
- Store knowledge records.
- Store categories and machine information.
- Maintain approval history.
- Store basic activity logs.

SQLite is selected because it is lightweight, free, easy to configure, and suitable for the initial academic prototype.

### 4.4 Search Engine

**Technology:** SQLite FTS5.

Responsibilities:

- Index approved knowledge.
- Search titles and descriptions.
- Support keyword-based retrieval.
- Rank matching results.

If FTS5 is unavailable in the installed SQLite build, a basic SQL `LIKE` search will be used as a fallback.

### 4.5 AI Module

The AI module will be optional.

Possible responsibilities:

- Convert natural-language questions into search queries.
- Retrieve relevant knowledge.
- Generate answers from retrieved records.
- Generate draft SOPs from approved source material.

The initial application must remain fully functional without an external AI API.

## 5. Component Interaction

The normal knowledge workflow is:

1. User submits knowledge through the frontend.
2. Frontend sends a request to FastAPI.
3. Backend validates the input.
4. Backend stores the record in SQLite.
5. Record enters the pending review queue.
6. Supervisor reviews the record.
7. Approved records become searchable.
8. Search module retrieves relevant records.
9. Frontend displays the results.

## 6. Suggested Project Structure

```text
KnowForge-AI/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── init_db.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   └── knowledge.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   └── knowledge.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── knowledge.py
│   │   ├── review.py
│   │   └── search.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── knowledge_service.py
│   │   ├── review_service.py
│   │   └── search_service.py
│   │
│   ├── ai/
│   │   ├── retrieval.py
│   │   └── answer_generator.py
│   │
│   └── templates/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── data/
│   └── .gitkeep
│
├── tests/
│
├── docs/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

This is the proposed structure. It may be adjusted during implementation.

## 7. Deployment Architecture

The first version will run locally.

```mermaid
flowchart LR
    A[User Browser] --> B[Local FastAPI Server]
    B --> C[(Local SQLite Database)]
    B --> D[Local Search Engine]
    B --> E[Optional Local AI Model]
```

The application should be demonstrable on a single laptop without paid cloud infrastructure.

## 8. Architectural Principles

1. Keep the architecture simple.
2. Separate responsibilities into modules.
3. Avoid unnecessary external dependencies.
4. Use a single database initially.
5. Keep AI functionality optional.
6. Validate all user input.
7. Apply role-based access control.
8. Preserve knowledge approval history.
9. Never automatically approve AI-generated content.
10. Keep the system easy to test and maintain.

## 9. Scalability Considerations

The initial architecture is intended for an academic prototype and small-scale demonstration.

Possible future improvements:

- PostgreSQL for larger deployments.
- Dedicated vector database if semantic search becomes necessary.
- Object storage for uploaded documents.
- Background workers for long-running processing.
- Separate AI inference service.
- On-premises deployment for industrial environments.

These are future options, not MVP requirements.
