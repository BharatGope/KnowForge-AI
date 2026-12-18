# Backend Implementation – KnowForge AI

The KnowForge AI backend is developed using Python and FastAPI, with PostgreSQL as the primary database. It provides secure authentication, organization registration, email verification, token-based session management, and role-based authorization.

The backend follows a modular architecture that separates API routes, database models, schemas, business logic, and security services.

## 1. PostgreSQL Database Setup

Configured PostgreSQL as the primary relational database for storing and managing application data.

**Implementation details:**
- Established a connection between FastAPI and PostgreSQL.
- Configured SQLAlchemy database engine and session management.
- Implemented a reusable database dependency for API endpoints.
- Configured environment-based database credentials.

**Important files:**
- `app/core/config.py` – Manages application configuration and environment variables.
- `app/db/database.py` – Creates the SQLAlchemy engine, session factory, Base class, and database dependency.
- `.env` – Stores database credentials and application secrets.
- `.env.example` – Provides an example of required environment variables.

## 2. SQLAlchemy Models and Alembic Migrations

Implemented SQLAlchemy ORM models to represent the application's database structure and Alembic to manage database schema changes.

**Implementation details:**
- Created models for organizations, users, roles, permissions, and authentication tokens.
- Established foreign-key relationships and database constraints.
- Used UUIDs as primary keys.
- Implemented version-controlled database migrations.
- Enabled automatic migration generation by comparing models with the database schema.

**Important files:**
- `app/models/organization.py` – Organization database model.
- `app/models/user.py` – User database model.
- `app/models/role.py` – Role database model.
- `app/models/permission.py` – Permission database model.
- `app/models/user_role.py` – Connects users with roles.
- `app/models/role_permission.py` – Connects roles with permissions.
- `app/models/email_verification.py` – Stores email verification tokens.
- `app/models/refresh_token.py` – Stores hashed refresh tokens.
- `app/models/password_reset_token.py` – Stores hashed password-reset tokens.
- `app/models/__init__.py` – Registers database models.
- `migrations/env.py` – Configures Alembic migration execution and model metadata.
- `migrations/versions/` – Contains version-controlled migration scripts.
- `alembic.ini` – Alembic configuration.

## 3. Organization Registration

Implemented organization registration with automatic creation of an organization and its initial administrator account.

**Implementation details:**
- Accepts organization name, administrator name, email, and password.
- Generates a unique organization slug.
- Checks for existing email addresses.
- Hashes the administrator's password before storing it.
- Automatically creates an Organization Admin role.
- Assigns the administrator role to the newly registered user.
- Initiates email verification.

**Important files:**
- `app/schemas/auth.py` – Defines organization registration request validation.
- `app/services/registration_service.py` – Contains organization and administrator account creation logic.
- `app/models/organization.py` – Stores organization information.
- `app/models/user.py` – Stores administrator account information.
- `app/models/role.py` – Stores the initial administrator role.
- `app/models/user_role.py` – Assigns the administrator role to the user.
- `app/api/auth.py` – Exposes the registration API endpoint.

## 4. Email Verification with OTP

Implemented email verification using six-digit One-Time Passwords (OTPs) delivered through Gmail SMTP.

**Implementation details:**
- Generates cryptographically secure six-digit OTPs.
- Hashes OTPs before storing them in PostgreSQL.
- Sends verification codes through Gmail SMTP.
- Implements a 10-minute OTP expiration period.
- Restricts incorrect verification attempts to five.
- Implements a 60-second resend cooldown.
- Marks successfully verified OTPs as used.
- Updates the user's email verification status.

**Important files:**
- `app/models/email_verification.py` – Stores OTP hashes, expiration, attempt count, and usage timestamps.
- `app/services/verification_service.py` – Handles OTP generation, hashing, delivery, and verification.
- `app/services/email_service.py` – Handles SMTP email delivery.
- `app/schemas/auth.py` – Defines OTP verification and resend request schemas.
- `app/api/auth.py` – Exposes email verification endpoints.

## 5. Secure Login and Password Hashing (Argon2)

Implemented secure authentication using Argon2 password hashing.

**Implementation details:**
- Normalizes email addresses during login.
- Validates user credentials.
- Verifies passwords against stored Argon2 hashes.
- Prevents inactive or unverified accounts from logging in.
- Generates authentication tokens after successful login.
- Never stores plain-text passwords in the database.

**Important files:**
- `app/core/security.py` – Implements password hashing and password verification.
- `app/services/auth_service.py` – Contains login authentication logic.
- `app/schemas/auth.py` – Defines login request and token response schemas.
- `app/api/auth.py` – Exposes the login endpoint.

## 6. JWT Access and Refresh Tokens

Implemented JWT-based authentication using separate access and refresh tokens.

**Implementation details:**
- Access tokens have a configurable 15-minute lifetime.
- Refresh tokens have a configurable seven-day lifetime.
- Tokens contain user identity, token type, issue time, and expiration.
- Refresh tokens include a unique JWT ID (`jti`).
- Token decoding validates signatures, expiration, and expected token type.
- Refresh tokens are stored in the database only as HMAC-SHA256 hashes.

**Important files:**
- `app/core/jwt_service.py` – Generates and decodes JWT access and refresh tokens.
- `app/services/token_service.py` – Hashes and verifies refresh tokens using HMAC-SHA256.
- `app/models/refresh_token.py` – Stores refresh-token hashes and revocation information.
- `app/core/config.py` – Defines token expiration and JWT configuration.
- `app/services/auth_service.py` – Handles token generation during login.

## 7. Refresh-Token Rotation

Implemented refresh-token rotation to improve session security.

**Implementation details:**
- Validates the submitted refresh token.
- Verifies its signature, expiration, and token type.
- Checks the corresponding stored token hash.
- Revokes the previous refresh token.
- Generates a new access token and refresh token.
- Stores the new refresh-token hash in PostgreSQL.
- Rejects previously rotated refresh tokens.

**Important files:**
- `app/services/auth_service.py` – Implements refresh-token rotation.
- `app/services/token_service.py` – Verifies stored token hashes.
- `app/core/jwt_service.py` – Validates and generates JWTs.
- `app/models/refresh_token.py` – Stores token and revocation information.
- `app/api/auth.py` – Exposes the refresh endpoint.

## 8. Secure Logout

Implemented logout functionality using refresh-token revocation.

**Implementation details:**
- Accepts a refresh token from the client.
- Validates the token and identifies its corresponding database record.
- Marks the refresh token as revoked.
- Prevents the revoked token from being used again for token refresh.

**Important files:**
- `app/services/auth_service.py` – Contains logout and token revocation logic.
- `app/models/refresh_token.py` – Stores token revocation timestamps.
- `app/schemas/auth.py` – Defines the logout request schema.
- `app/api/auth.py` – Exposes the logout endpoint.

## 9. Role-Based Access Control (RBAC)

Implemented a role-based authorization architecture to manage user access according to organizational responsibilities.

**Initial roles:**
- Worker
- Supervisor
- Maintenance Engineer
- Management
- Organization Admin

**Implementation details:**
- Supports assigning roles to users.
- Supports assigning multiple permissions to roles.
- Restricts role retrieval to the user's organization.
- Automatically assigns the Organization Admin role during organization registration.
- Separates user-role and role-permission relationships.

**Important files:**
- `app/models/role.py` – Defines organization-specific roles.
- `app/models/user_role.py` – Connects users with roles.
- `app/models/role_permission.py` – Connects roles with permissions.
- `app/services/authorization_service.py` – Retrieves user roles and permissions.
- `app/services/permission_seed_service.py` – Defines default permissions and assigns them to Organization Admin roles.
- `seed_permissions.py` – Executes permission seeding.

## 10. Permission-Based Authorization

Implemented granular permission checks to control access to individual application operations.

**Examples of permissions:**
- `knowledge.create`
- `knowledge.read`
- `knowledge.update`
- `knowledge.delete`
- `knowledge.approve`
- `users.manage`
- `roles.manage`
- `analytics.view`
- `analytics.export`

**Implementation details:**
- Defines permissions using unique permission codes.
- Retrieves permissions through the user's assigned roles.
- Checks permissions before allowing protected API operations.
- Returns HTTP 403 Forbidden when the required permission is missing.
- Uses the authenticated user obtained through JWT-based authentication.

**Important files:**
- `app/models/permission.py` – Defines available permissions.
- `app/services/authorization_service.py` – Retrieves permissions assigned to users.
- `app/core/permissions.py` – Implements the reusable `require_permission()` dependency.
- `app/core/dependencies.py` – Provides authenticated-user dependencies.
- `app/api/auth.py` – Exposes authorization-related endpoints.

## 11. Forgot Password

Implemented a secure password-recovery request workflow.

**Implementation details:**
- Accepts a registered user's email address.
- Generates a cryptographically secure random reset token.
- Stores only the HMAC-SHA256 hash of the token.
- Sends a password-reset link through Gmail SMTP.
- Implements a 15-minute token expiration period.
- Invalidates previous unused reset tokens when a new reset is issued.
- Uses a generic API response to prevent account enumeration.
- Implements a 60-second per-account request cooldown.

**Important files:**
- `app/services/password_reset_service.py` – Handles reset-token generation, hashing, and email delivery.
- `app/models/password_reset_token.py` – Stores password-reset token information.
- `app/services/email_service.py` – Sends password-reset emails.
- `app/schemas/auth.py` – Defines the forgot-password request schema.
- `app/api/auth.py` – Exposes the forgot-password endpoint.
- `app/core/config.py` – Defines password-reset configuration.

## 12. Reset Password

Implemented secure password resetting using time-limited, single-use reset tokens.

**Implementation details:**
- Validates the submitted reset token.
- Verifies the token hash and expiration.
- Prevents reuse of previously consumed tokens.
- Validates the new password and its confirmation.
- Hashes the new password using Argon2.
- Updates the user's password in PostgreSQL.
- Invalidates other outstanding password-reset tokens.
- Revokes all active refresh-token sessions after a successful reset.

**Important files:**
- `app/services/password_reset_service.py` – Implements reset-token validation and password update logic.
- `app/core/security.py` – Hashes the new password using Argon2.
- `app/models/password_reset_token.py` – Tracks reset-token expiration and usage.
- `app/models/refresh_token.py` – Supports revocation of existing sessions.
- `app/schemas/auth.py` – Defines reset-password request validation.
- `app/api/auth.py` – Exposes the reset-password endpoint.

## 13. Password-Reset Database Migration

Created and applied an Alembic migration to introduce the password-reset token table.

**Implementation details:**
- Generated the migration automatically from SQLAlchemy model metadata.
- Created the `password_reset_tokens` table in PostgreSQL.
- Added UUID primary key and user foreign-key relationship.
- Added token hash, expiration, usage, and creation timestamp columns.
- Verified that the migration was successfully applied.
- Confirmed that the database is running the latest Alembic revision.

**Important files:**
- `app/models/password_reset_token.py` – Defines the password-reset database model.
- `app/models/__init__.py` – Registers the model.
- `migrations/env.py` – Makes the model available to Alembic.
- `migrations/versions/653108885cba_add_password_reset_tokens_table.py` – Migration that creates the password-reset table.
- `alembic.ini` – Alembic configuration.

---

## Backend Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Authentication | JWT |
| Password Hashing | Argon2 |
| Token Hashing | HMAC-SHA256 |
| Email Delivery | Gmail SMTP |
| Authorization | RBAC and Permission-Based Authorization |
| API Documentation | Swagger UI (OpenAPI) |

## Backend Architecture

The backend follows a modular, service-oriented structure:

- `app/api/` – API routes and endpoints.
- `app/core/` – Application configuration, security, JWT, dependencies, and permissions.
- `app/db/` – Database connection and session management.
- `app/models/` – SQLAlchemy database models.
- `app/schemas/` – Pydantic request and response schemas.
- `app/services/` – Business logic, authentication, authorization, email, and token services.
- `migrations/` – Database schema versioning and migration scripts.

**Current Development Status:** Authentication, organization registration, email verification, session management, and foundational authorization are implemented and tested. Organization management and industrial knowledge-management modules are part of the next development phase.
