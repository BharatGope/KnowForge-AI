
# KnowForge AI — Security and Privacy Requirements

## 1. Introduction

This document defines the security and privacy requirements of KnowForge AI.

The application may contain operational knowledge, maintenance procedures, machine information, and user details. Therefore, appropriate security controls must be implemented.

## 2. Security Objectives

1. Protect user accounts.
2. Prevent unauthorized access.
3. Protect industrial knowledge.
4. Maintain data integrity.
5. Preserve approval history.
6. Prevent unauthorized modification.
7. Avoid exposing sensitive information.
8. Provide secure local deployment.

## 3. Authentication

All users must authenticate before accessing protected application features.

Requirements:

- Unique usernames.
- Password hashing.
- Login validation.
- Logout functionality.
- Account activation and deactivation.
- Secure session management.

Passwords must never be stored in plain text.

Recommended password hashing: Argon2id using a maintained Python password-hashing library.

## 4. Authorization

The application will implement Role-Based Access Control (RBAC).

| Function | Admin | Supervisor | Worker | Technician |
|---|---|---|---|---|
| Login | Yes | Yes | Yes | Yes |
| Submit Knowledge | Yes | Yes | Yes | Yes |
| View Approved Knowledge | Yes | Yes | Yes | Yes |
| View Own Drafts | Yes | Yes | Yes | Yes |
| Review Submissions | Yes | Yes | No | No |
| Manage Users | Yes | No | No | No |
| Manage Categories | Yes | No | No | No |
| Manage Machines | Yes | No | No | No |
| View Review History | Yes | Yes | Own records where applicable | Own records where applicable |

The backend must enforce permissions. Hiding a button in the frontend is not sufficient security.

## 5. Data Protection

The application must:

- Validate all incoming information.
- Use parameterized database queries or a safe ORM.
- Avoid exposing password hashes.
- Avoid logging passwords or session tokens.
- Restrict access to local database files.
- Keep secrets outside source code.
- Avoid storing unnecessary personal information.

## 6. Session Security

The application should use secure session handling.

Requirements:

- Use HttpOnly cookies.
- Use SameSite cookie settings.
- Enable Secure cookies when using HTTPS.
- Expire inactive sessions.
- Invalidate sessions on logout.
- Protect state-changing requests against CSRF when cookie-based authentication is used.

## 7. Input Validation

Every input must be validated on the backend.

Examples:

- Username length limits.
- Password length requirements.
- Required title and description.
- Valid category IDs.
- Valid machine IDs.
- Valid role values.
- Valid knowledge status transitions.
- Maximum text length.

The application must reject unexpected or malformed input.

## 8. File Upload Security

File uploads are not mandatory for the initial MVP.

If introduced later:

- Restrict allowed file types.
- Restrict maximum file size.
- Generate safe server-side filenames.
- Do not trust user-supplied file extensions.
- Prevent executable files from being uploaded.
- Store files outside publicly executable directories.
- Validate file contents where practical.

## 9. Industrial Safety

KnowForge AI is a knowledge management system, not an industrial control system.

The application must not:

- Directly control machines.
- Change machine settings.
- Replace official safety procedures.
- Automatically publish AI-generated SOPs.
- Present unverified AI responses as approved instructions.

AI-generated content must be labeled as a draft and reviewed by an authorized supervisor before becoming official knowledge.

## 10. Audit and Review History

Important actions should be recorded.

Examples:

- User login and logout events.
- Knowledge submission.
- Knowledge approval.
- Knowledge rejection.
- Knowledge modification.
- User role changes.
- Account activation and deactivation.

Review history should identify:

- Knowledge record.
- Reviewer.
- Decision.
- Comments.
- Date and time.

Sensitive information such as passwords must never be included in activity logs.

## 11. Privacy Requirements

The application should collect only the information necessary for its operation.

Examples:

- User name.
- Username.
- Password hash.
- Role.
- Knowledge submissions.
- Relevant activity history.

The application should not collect unnecessary personal data.

Users should be informed about what information is stored and why.

## 12. Backup and Recovery

Requirements:

- Provide a way to back up the SQLite database.
- Store backups securely.
- Test database restoration.
- Avoid committing real database files to public repositories.
- Keep sample data separate from real industrial information.

## 13. Security Testing

The team should test:

- Invalid login attempts.
- Unauthorized API requests.
- Role bypass attempts.
- SQL injection attempts.
- Invalid input.
- Session expiration.
- Unauthorized record modification.
- Unauthorized approval actions.

## 14. Security Acceptance Criteria

| Requirement | Expected Result |
|---|---|
| Password Storage | Passwords are hashed. |
| Authentication | Protected endpoints require login. |
| Authorization | Role restrictions are enforced. |
| Database | Queries are parameterized or ORM-managed. |
| Sessions | Logout invalidates the session. |
| Validation | Invalid input is rejected. |
| Audit | Review decisions are recorded. |
| AI Safety | AI-generated content cannot be auto-approved. |

## 15. Limitations

The academic prototype is not certified for deployment in safety-critical industrial environments.

A production deployment would require additional security assessment, operational policies, backup procedures, and infrastructure hardening.
