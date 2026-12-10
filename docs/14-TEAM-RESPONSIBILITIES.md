
# KnowForge AI — Team Responsibilities

## 1. Introduction

KnowForge AI will be developed by a team of four members as a final-year academic project.

This document defines the responsibilities, ownership areas, collaboration rules, and expected contributions of each member.

## 2. Team Structure

The team will have four primary responsibility areas:

| Member | Role | Primary Responsibility |
|---|---|---|
| Member 1 | Project Lead and Backend Developer | Project coordination, backend architecture, integration |
| Member 2 | Backend and Database Developer | Database design, knowledge management, APIs |
| Member 3 | Frontend Developer | UI/UX, frontend implementation, API integration |
| Member 4 | AI/ML and Testing Developer | Search evaluation, optional AI/RAG, testing |

Actual member names should be added after the team confirms the final allocation.

## 3. Member 1 — Project Lead and Backend Developer

### Responsibilities

- Coordinate project development.
- Maintain the development roadmap.
- Review project requirements.
- Design backend architecture.
- Develop FastAPI application structure.
- Implement authentication.
- Implement role-based access control.
- Review pull requests.
- Coordinate integration between modules.
- Track project progress.
- Maintain technical documentation.

### Primary Deliverables

- Backend application foundation.
- Authentication module.
- Authorization module.
- API integration.
- Project coordination.
- Final technical integration.

### Suggested GitHub Areas

- `app/main.py`
- `app/config.py`
- `app/routers/auth.py`
- `app/services/auth_service.py`

## 4. Member 2 — Backend and Database Developer

### Responsibilities

- Design SQLite database schema.
- Implement database initialization.
- Create user, knowledge, category, and machine models.
- Implement knowledge submission APIs.
- Implement knowledge editing and retrieval.
- Implement approval workflow APIs with the project lead.
- Maintain database integrity.
- Write database-related tests.

### Primary Deliverables

- Database schema.
- Knowledge management module.
- Database initialization scripts.
- Knowledge APIs.
- Review workflow support.

### Suggested GitHub Areas

- `app/database/`
- `app/models/`
- `app/schemas/`
- `app/routers/knowledge.py`
- `app/services/knowledge_service.py`

## 5. Member 3 — Frontend Developer

### Responsibilities

- Design the application layout.
- Develop login interface.
- Develop dashboards.
- Develop knowledge submission forms.
- Develop search interface.
- Develop knowledge detail pages.
- Develop supervisor review dashboard.
- Integrate frontend with backend APIs.
- Implement responsive layouts.
- Perform frontend usability testing.

### Primary Deliverables

- Login page.
- Role-based dashboard.
- Knowledge submission interface.
- Search interface.
- Review interface.
- Responsive web application.

### Suggested GitHub Areas

- `static/`
- `app/templates/`

## 6. Member 4 — AI/ML and Testing Developer

### Responsibilities

- Study the knowledge retrieval requirements.
- Implement SQLite FTS5 search support with the backend team.
- Prepare a sample industrial knowledge dataset.
- Design search evaluation questions.
- Measure retrieval precision and recall.
- Write backend unit and integration tests.
- Perform security and usability testing.
- Experiment with local embeddings or LLMs if feasible.
- Implement optional RAG functionality.
- Document AI limitations and evaluation results.

### Primary Deliverables

- Search evaluation dataset.
- Testing suite.
- Test reports.
- Optional AI/RAG module.
- Retrieval evaluation report.

### Suggested GitHub Areas

- `app/ai/`
- `app/services/search_service.py`
- `tests/`

## 7. Shared Responsibilities

Every member must:

- Understand the complete project.
- Participate in requirement discussions.
- Review project documentation.
- Follow GitHub collaboration rules.
- Write readable code.
- Test assigned functionality.
- Attend team meetings.
- Help with integration.
- Contribute to the final report.
- Prepare for project demonstrations and viva.

## 8. Responsibility Matrix

Legend:

- R = Responsible for implementation.
- A = Accountable for final ownership.
- C = Consulted.
- I = Informed.

| Activity | Member 1 | Member 2 | Member 3 | Member 4 |
|---|---|---|---|---|
| Project Planning | A/R | C | C | C |
| Requirement Analysis | A/R | C | C | C |
| Backend Architecture | A/R | C | I | C |
| Authentication | A/R | C | C | C |
| Database Design | C | A/R | I | C |
| Knowledge APIs | C | A/R | C | C |
| Approval Workflow | A | R | C | C |
| Frontend Design | C | I | A/R | C |
| Frontend Integration | A | C | R | C |
| Search Implementation | C | R | C | A/R |
| Optional AI/RAG | C | C | I | A/R |
| Testing | C | C | C | A/R |
| Integration | A/R | R | R | R |
| Final Documentation | A | R | R | R |
| Presentation | R | R | R | R |

## 9. Collaboration Rules

### GitHub Rules

1. Do not directly push unfinished work to main.
2. Use feature branches.
3. Create issues for assigned tasks.
4. Submit pull requests for review.
5. Test before merging.
6. Write meaningful commit messages.
7. Resolve merge conflicts carefully.
8. Keep documentation updated.

### Suggested Commit Messages

```text
feat: add user authentication
feat: implement knowledge submission
feat: add supervisor approval workflow
feat: implement keyword search
fix: resolve login validation issue
test: add knowledge API tests
docs: update system architecture
```

## 10. Communication

The team should maintain:

- Regular progress meetings.
- Shared task tracking.
- GitHub issue updates.
- A common communication channel.
- Documentation of important decisions.

Suggested meeting frequency: Once or twice per week.

## 11. Progress Tracking

Each member should update:

- Completed tasks.
- Current tasks.
- Blockers.
- Upcoming tasks.
- Pull request status.

GitHub Projects or GitHub Issues can be used for tracking without additional cost.

## 12. Knowledge Sharing

No member should become the only person who understands a critical module.

Each member should:

- Explain their module to the team.
- Document setup instructions.
- Participate in code reviews.
- Help another member understand integration points.

## 13. Academic Contribution

All four members should be able to explain:

- Problem statement.
- System architecture.
- Database design.
- API structure.
- Knowledge lifecycle.
- Search implementation.
- Security mechanisms.
- Testing methodology.
- AI/RAG concepts, if implemented.

Individual contributions should be recorded honestly for the final academic report.

## 14. Final Deliverables by Team

The complete team is responsible for delivering:

1. Working KnowForge AI application.
2. Source code repository.
3. Project documentation.
4. Database schema.
5. API documentation.
6. Testing report.
7. Installation guide.
8. Final project report.
9. Presentation slides.
10. Live demonstration.
