
# KnowForge AI — Database Design

## 1. Introduction

This document defines the database structure required by KnowForge AI.

The initial implementation will use SQLite to store users, knowledge records, categories, machine information, review history, and activity logs.

## 2. Database Selection

**Selected Database:** SQLite

Reasons:

- Free and open source.
- No separate database server required.
- Easy local setup.
- Suitable for academic projects.
- Supports SQL queries and transactions.
- Supports Full-Text Search through FTS5 when available.

## 3. Database Tables

The initial database will contain the following tables:

| Table | Purpose |
|---|---|
| users | Stores user accounts and roles. |
| categories | Stores knowledge categories. |
| machines | Stores machine information. |
| knowledge_records | Stores captured knowledge. |
| review_history | Stores approval and rejection decisions. |
| activity_logs | Stores important system activities. |

## 4. Entity Relationship Diagram

```mermaid
erDiagram
    USERS ||--o{ KNOWLEDGE_RECORDS : creates
    USERS ||--o{ REVIEW_HISTORY : reviews
    USERS ||--o{ ACTIVITY_LOGS : performs
    CATEGORIES ||--o{ KNOWLEDGE_RECORDS : classifies
    MACHINES ||--o{ KNOWLEDGE_RECORDS : relates_to
    KNOWLEDGE_RECORDS ||--o{ REVIEW_HISTORY : has

    USERS {
        int id PK
        string name
        string username
        string password_hash
        string role
        boolean is_active
        datetime created_at
    }

    CATEGORIES {
        int id PK
        string name
        string description
    }

    MACHINES {
        int id PK
        string name
        string machine_code
        string description
    }

    KNOWLEDGE_RECORDS {
        int id PK
        int author_id FK
        int category_id FK
        int machine_id FK
        string title
        text description
        text procedure_steps
        text tags
        string status
        datetime created_at
        datetime updated_at
    }

    REVIEW_HISTORY {
        int id PK
        int knowledge_id FK
        int reviewer_id FK
        string decision
        text comments
        datetime reviewed_at
    }

    ACTIVITY_LOGS {
        int id PK
        int user_id FK
        string action
        string entity_type
        int entity_id
        datetime created_at
    }
```

## 5. Table Specifications

### 5.1 users

Stores registered user information.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| name | TEXT | NOT NULL |
| username | TEXT | UNIQUE, NOT NULL |
| password_hash | TEXT | NOT NULL |
| role | TEXT | NOT NULL |
| is_active | INTEGER | Default 1 |
| created_at | DATETIME | NOT NULL |

Allowed roles:

- ADMIN
- SUPERVISOR
- WORKER
- TECHNICIAN

Passwords must never be stored in plain text.

### 5.2 categories

Stores categories used to classify knowledge.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key |
| name | TEXT | UNIQUE, NOT NULL |
| description | TEXT | Optional |

Example categories:

- Machine Maintenance
- Troubleshooting
- Safety Procedures
- Production Process
- Quality Control
- Equipment Operation

### 5.3 machines

Stores machine details.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key |
| name | TEXT | NOT NULL |
| machine_code | TEXT | UNIQUE |
| description | TEXT | Optional |

### 5.4 knowledge_records

Stores captured operational knowledge.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key |
| author_id | INTEGER | Foreign Key to users |
| category_id | INTEGER | Foreign Key to categories |
| machine_id | INTEGER | Nullable Foreign Key to machines |
| title | TEXT | NOT NULL |
| description | TEXT | NOT NULL |
| procedure_steps | TEXT | Optional |
| tags | TEXT | Optional |
| status | TEXT | NOT NULL |
| rejection_reason | TEXT | Optional |
| created_at | DATETIME | NOT NULL |
| updated_at | DATETIME | NOT NULL |

Allowed statuses:

- DRAFT
- PENDING
- APPROVED
- REJECTED
- ARCHIVED

`procedure_steps` and `tags` may initially be stored as JSON-serialized text to avoid unnecessary table complexity.

### 5.5 review_history

Stores supervisor review decisions.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key |
| knowledge_id | INTEGER | Foreign Key |
| reviewer_id | INTEGER | Foreign Key |
| decision | TEXT | NOT NULL |
| comments | TEXT | Optional |
| reviewed_at | DATETIME | NOT NULL |

Allowed decisions:

- APPROVED
- REJECTED
- RETURNED_FOR_CORRECTION

### 5.6 activity_logs

Stores important actions performed in the application.

| Column | Type | Constraints |
|---|---|---|
| id | INTEGER | Primary Key |
| user_id | INTEGER | Nullable Foreign Key |
| action | TEXT | NOT NULL |
| entity_type | TEXT | Optional |
| entity_id | INTEGER | Optional |
| created_at | DATETIME | NOT NULL |

## 6. Search Index

The system may use SQLite FTS5 to index approved knowledge.

Suggested indexed fields:

- title
- description
- tags

The search index must be updated when a knowledge record is approved, edited, archived, or otherwise changes search eligibility.

Search results must only include approved records for ordinary users.

## 7. Relationships

1. One user can create multiple knowledge records.
2. One category can contain multiple knowledge records.
3. One machine can be associated with multiple knowledge records.
4. One knowledge record can have multiple review history entries.
5. One supervisor can review multiple knowledge records.
6. One user can generate multiple activity log entries.

## 8. Database Constraints

- Usernames must be unique.
- Required fields cannot be empty.
- Foreign key constraints must be enabled.
- Only valid role values are accepted.
- Only valid knowledge statuses are accepted.
- Approved records must have a recorded approval decision.
- Deleting users should not silently delete historical knowledge records.
- Important review history should be preserved.

## 9. Backup Strategy

For the academic prototype:

- Keep the SQLite database in the local `data/` directory.
- Provide a manual database backup option.
- Do not commit real user data or production database files to GitHub.
- Test restoration using a copied database file.

## 10. Future Improvements

The following are optional:

- Separate attachments table.
- Document metadata and version management.
- Knowledge revision tracking.
- Vector embeddings.
- PostgreSQL migration.
- Advanced audit history.
