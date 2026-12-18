## Backend Implementation – Completed Features

### 1. PostgreSQL Database Setup
Configured PostgreSQL as the primary relational database for securely storing organization, user, authentication, role, and permission data.

### 2. SQLAlchemy Models and Alembic Migrations
Implemented database models using SQLAlchemy ORM and configured Alembic for managing database schema changes through version-controlled migrations.

### 3. Organization Registration
Implemented organization registration with automatic organization creation, administrator account creation, and initial role assignment.

### 4. Email Verification with OTP
Implemented email verification using six-digit OTPs delivered through Gmail SMTP, with expiration, resend cooldown, attempt limits, and single-use verification.

### 5. Secure Login and Password Hashing (Argon2)
Implemented secure user authentication and password storage using Argon2 hashing to protect user credentials.

### 6. JWT Access and Refresh Tokens
Implemented JWT-based authentication with short-lived access tokens and longer-lived refresh tokens for secure session management.

### 7. Refresh-Token Rotation
Implemented refresh-token rotation, where each successful refresh generates new tokens and revokes the previous refresh token to prevent its reuse.

### 8. Secure Logout
Implemented logout functionality that revokes the user's active refresh token, preventing further use of that session.

### 9. Role-Based Access Control (RBAC)
Implemented a role-based authorization structure allowing users to receive roles such as Worker, Supervisor, Maintenance Engineer, Management, and Organization Admin.

### 10. Permission-Based Authorization
Implemented granular permission checks to control access to specific operations, such as creating knowledge, managing users, approving submissions, and viewing analytics.

### 11. Forgot Password
Implemented a password recovery workflow that generates secure, time-limited reset tokens and sends password-reset links through email.

### 12. Reset Password
Implemented secure password resetting with token validation, expiration checks, single-use tokens, Argon2 password hashing, and revocation of existing refresh-token sessions.

### 13. Password-Reset Database Migration
Created and applied an Alembic migration to add the `password_reset_tokens` table to PostgreSQL for securely managing password-reset requests and token status.

---

**Backend Technology Stack**

- **Language:** Python
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Database Migrations:** Alembic
- **Authentication:** JWT
- **Password Hashing:** Argon2
- **Email Service:** Gmail SMTP
- **Authorization:** RBAC and Permission-Based Access Control