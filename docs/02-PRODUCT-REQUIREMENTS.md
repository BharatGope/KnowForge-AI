# KnowForge AI — Product Requirements Document (PRD)

**Version:** 1.0  
**Status:** Proposed  
**Project:** Final Year Engineering Project  
**Team Size:** 4

---

## 1. Product Overview

KnowForge AI is an intelligent industrial knowledge management platform designed to capture, structure, preserve, and retrieve organizational knowledge.

The system will combine traditional knowledge management with AI-assisted processing and retrieval.

It will provide a centralized platform where employees can document practical knowledge and access previously verified information.

## 2. Product Vision

Make industrial knowledge accessible, reusable, and independent of individual employee memory.

## 3. Target Audience

- Manufacturing MSMEs.
- Industrial operators.
- Maintenance technicians.
- Production supervisors.
- Industrial engineers.
- Knowledge administrators.

## 4. Core Product Modules

### Module 1: Authentication and User Management

Purpose:
Control access to the application.

Features:
- User registration (admin-controlled or approved onboarding).
- Login and logout.
- Role-based access.
- Password hashing.
- User profile.
- Account activation/deactivation.

Roles:

| Role | Access |
|---|---|
| Admin | Complete system management |
| Supervisor | Review and approve knowledge |
| Worker | Submit and search knowledge |

### Module 2: Knowledge Capture

Purpose:
Allow employees to document industrial knowledge.

Features:
- Text-based knowledge submission.
- Machine/process identification.
- Category selection.
- Problem description.
- Symptoms.
- Possible causes.
- Solution or procedure.
- Safety notes.
- Tags.
- Optional attachment support.
- Optional voice transcription.

Knowledge types:
- Machine Troubleshooting
- Maintenance
- Production Process
- Safety
- Operational Tips
- Lessons Learned
- Standard Operating Procedures

### Module 3: AI-Assisted Knowledge Structuring

Purpose:
Convert unstructured information into structured knowledge.

Example input:

"The motor becomes very hot after running for a long time. Sometimes it stops working."

Expected structured draft:

- Title: Motor Overheating
- Category: Troubleshooting
- Equipment: Electric Motor
- Problem: Motor temperature increases during extended operation.
- Symptoms: Excessive heat and unexpected stoppage.
- Possible Causes: Requires technician investigation.
- Solution: Not provided in the original note.
- Safety Notes: Follow approved electrical isolation procedures.

Important:
The AI must not invent a solution when the source does not contain one.

Features:
- Extract important information.
- Identify equipment and processes.
- Generate a suggested title.
- Extract symptoms and possible causes when explicitly present.
- Identify missing information.
- Suggest tags.
- Allow manual editing.

AI output remains a draft.

### Module 4: Human Review and Approval

Purpose:
Ensure knowledge is reviewed before being treated as verified organizational knowledge.

Workflow:

Draft
  ↓
Pending Review
  ↓
Supervisor Review
  ↓
Approved / Rejected / Changes Requested

Features:
- Review queue.
- Full knowledge preview.
- Approval.
- Rejection.
- Request changes.
- Reviewer comments.
- Review history.

### Module 5: Persistent Knowledge Repository

Purpose:
Store structured knowledge permanently.

Features:
- Centralized storage.
- Record identification.
- Metadata.
- Categories.
- Tags.
- Machine relationships.
- Author information.
- Approval information.
- Creation and update timestamps.
- Revision history.

### Module 6: Knowledge Search

Purpose:
Allow users to find relevant information.

Features:
- Keyword search.
- Machine-based filtering.
- Category filtering.
- Tag filtering.
- Search result snippets.
- Knowledge detail page.
- Approved-only search.

### Module 7: AI Knowledge Assistant

Purpose:
Allow employees to ask questions using natural language.

Example:

User:
"Why does the packaging machine stop frequently?"

System:
1. Searches approved knowledge.
2. Retrieves relevant records.
3. Selects useful evidence.
4. Generates an answer from that evidence.
5. Displays source references.

Features:
- Natural-language questions.
- Evidence retrieval.
- Source references.
- Related knowledge.
- No-answer response when evidence is insufficient.

### Module 8: SOP and Troubleshooting Draft Generator

Purpose:
Generate structured drafts from approved knowledge.

Features:
- SOP draft generation.
- Troubleshooting guide generation.
- Step organization.
- Required equipment identification.
- Source references.
- Manual editing.
- Export to Markdown or PDF as a future enhancement.

Generated documents must remain drafts until reviewed by an authorized person.

### Module 9: Multilingual Support

Purpose:
Improve accessibility for employees.

Possible capabilities:
- Hindi input.
- English input.
- Hindi responses.
- English responses.
- Future regional language support.
- Optional speech-to-text and text-to-speech.

This module is an extension and must not block the MVP.

### Module 10: Dashboard

Purpose:
Provide an overview of knowledge activity.

Features:
- Total knowledge records.
- Approved records.
- Pending submissions.
- Recent knowledge.
- Recent reviews.
- Category distribution.

Only show metrics appropriate to the user's role.

---

## 5. Main User Workflow

### Worker Workflow

1. Login.
2. Open dashboard.
3. Select Capture Knowledge.
4. Enter knowledge.
5. Request AI structuring if available.
6. Review the generated draft.
7. Edit information.
8. Submit for approval.
9. Track review status.
10. Search approved knowledge.

### Supervisor Workflow

1. Login.
2. Open review dashboard.
3. View pending submissions.
4. Inspect the submitted information.
5. Approve, reject, or request changes.
6. Add review comments.
7. View review history.

### Administrator Workflow

1. Login.
2. Manage users.
3. Assign roles.
4. Manage machine and category information.
5. View system activity.
6. Create backups.

---

## 6. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | User authentication | Must |
| FR-02 | Role-based access | Must |
| FR-03 | Knowledge submission | Must |
| FR-04 | Knowledge editing | Must |
| FR-05 | Knowledge review workflow | Must |
| FR-06 | Knowledge approval | Must |
| FR-07 | Knowledge rejection | Must |
| FR-08 | Persistent database storage | Must |
| FR-09 | Approved-only search | Must |
| FR-10 | Machine/category filters | Must |
| FR-11 | Knowledge detail page | Must |
| FR-12 | Review history | Should |
| FR-13 | AI-assisted structuring | Should |
| FR-14 | Evidence-based AI retrieval | Should |
| FR-15 | Dashboard | Should |
| FR-16 | SOP draft generation | Could |
| FR-17 | Voice input | Could |
| FR-18 | Multilingual support | Could |
| FR-19 | Semantic search | Could |
| FR-20 | Knowledge graph | Could |

## 7. Non-Functional Requirements

### Performance
- Search should respond quickly on the target dataset.
- Avoid unnecessary model inference.
- Use pagination for large result sets.

### Security
- Password hashing.
- Role-based authorization.
- Input validation.
- Secure session handling.
- No hardcoded secrets.

### Reliability
- Persistent storage.
- Database backups.
- Safe error handling.
- Transaction-based workflow changes.

### Usability
- Simple interface.
- Clear forms.
- Readable search results.
- Mobile-friendly layout as a design goal.

### Maintainability
- Modular source structure.
- Reusable components.
- Documented API.
- Automated tests.

### Cost
- No mandatory paid services.
- Local database.
- Optional local AI.
- Free/open-source tools wherever possible.

## 8. MVP Definition

The MVP must contain:

1. Authentication.
2. User roles.
3. Knowledge capture.
4. Knowledge editing.
5. Supervisor review.
6. Approval workflow.
7. Persistent storage.
8. Keyword search.
9. Approved-only retrieval.
10. Basic dashboard.

After the MVP works, the team can add AI-assisted structuring and retrieval.

## 9. Out of Scope

- Industrial machine automation.
- Direct PLC communication.
- Paid AI APIs as a requirement.
- Enterprise-scale deployment.
- Complex multi-agent architecture.
- Automatic safety recommendations.

## 10. Product Success Metrics

- Successful completion of knowledge submission workflow.
- Correct approval and rejection transitions.
- Search precision and recall.
- Search response time.
- Percentage of assistant answers with valid sources.
- Successful backup and restoration.
- Successful authorization tests.