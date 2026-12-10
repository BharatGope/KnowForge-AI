
# KnowForge AI — Development Roadmap

## 1. Introduction

This document defines the step-by-step development roadmap for KnowForge AI.

The project will be developed incrementally by a four-member team.

The primary goal is to deliver a working, tested, zero-mandatory-cost academic project before adding optional AI capabilities.

## 2. Development Approach

The project will follow an iterative development approach.

Each development phase will produce a working component.

The team should not start advanced AI development before completing the core knowledge management workflow.

## 3. Proposed Duration

Suggested duration: 16 weeks.

The actual schedule should be adjusted according to the college's final-year project submission dates.

## 4. Development Phases

### Phase 1: Requirement Finalization

**Duration:** Week 1

Tasks:

- Finalize project objectives.
- Review all project documentation.
- Confirm MVP scope.
- Confirm team responsibilities.
- Create GitHub issues.
- Finalize technology stack.
- Create initial development plan.

Deliverables:

- Approved PRD.
- Software Requirements Specification.
- System Architecture.
- Team Responsibility Plan.
- Development Issues.

### Phase 2: Development Environment Setup

**Duration:** Week 2

Tasks:

- Create project folder structure.
- Configure Python environment.
- Install FastAPI.
- Configure SQLite.
- Initialize Git repository.
- Configure GitHub workflow.
- Create initial FastAPI application.
- Test backend startup.

Deliverables:

- Working FastAPI application.
- SQLite connection.
- Initial repository structure.
- Development setup documentation.

### Phase 3: Authentication and User Management

**Duration:** Weeks 3–4

Tasks:

- Create user database table.
- Implement password hashing.
- Implement login and logout.
- Implement session handling.
- Implement role-based authorization.
- Create admin user management.
- Test protected routes.

Deliverables:

- Authentication module.
- User management module.
- Role-based access control.

### Phase 4: Knowledge Management

**Duration:** Weeks 5–6

Tasks:

- Create knowledge database schema.
- Create category and machine tables.
- Implement knowledge submission.
- Implement draft saving.
- Implement knowledge editing.
- Implement knowledge listing.
- Implement knowledge detail view.

Deliverables:

- Working knowledge management module.
- Database relationships.
- Knowledge submission interface.

### Phase 5: Approval Workflow

**Duration:** Week 7

Tasks:

- Create supervisor review dashboard.
- Implement pending submissions.
- Implement approval.
- Implement rejection.
- Implement return for correction.
- Maintain review history.
- Enforce status transitions.

Deliverables:

- Working approval workflow.
- Review history.
- Role-based review permissions.

### Phase 6: Search Module

**Duration:** Week 8

Tasks:

- Configure SQLite FTS5.
- Create search indexing.
- Implement keyword search.
- Add category filters.
- Add machine filters.
- Add pagination.
- Restrict general search to approved records.

Deliverables:

- Working knowledge search.
- Search interface.
- Initial search evaluation dataset.

### Phase 7: Frontend Integration

**Duration:** Weeks 9–10

Tasks:

- Complete dashboard.
- Integrate frontend with backend APIs.
- Implement navigation.
- Add form validation.
- Improve responsive layout.
- Add loading and error states.
- Test user journeys.

Deliverables:

- Integrated web application.
- Role-based dashboards.
- Responsive interface.

### Phase 8: Testing and Stabilization

**Duration:** Weeks 11–12

Tasks:

- Write unit tests.
- Write API tests.
- Test database operations.
- Test role permissions.
- Perform integration testing.
- Fix critical defects.
- Conduct usability testing.

Deliverables:

- Test execution report.
- Defect resolution report.
- Stable MVP.

### Phase 9: Optional AI and RAG

**Duration:** Weeks 13–14

This phase is optional and should begin only if the MVP is stable.

Tasks:

- Prepare knowledge retrieval pipeline.
- Create a manually verified question dataset.
- Experiment with semantic search if hardware permits.
- Evaluate a local LLM if practical.
- Implement source-grounded answers.
- Test insufficient-evidence handling.
- Keep AI-generated content as drafts.

Deliverables:

- Optional AI assistant.
- Retrieval evaluation report.
- AI demonstration.

If local AI is not feasible, improve the keyword search and demonstrate retrieved knowledge records instead.

### Phase 10: Finalization and Submission

**Duration:** Weeks 15–16

Tasks:

- Fix remaining defects.
- Prepare final documentation.
- Capture application screenshots.
- Prepare architecture and workflow diagrams.
- Prepare installation instructions.
- Prepare project report.
- Prepare presentation slides.
- Prepare viva questions.
- Conduct final demonstration.

Deliverables:

- Final working application.
- Source code.
- Final project report.
- Presentation.
- Testing report.
- Demonstration setup.

## 5. Milestone Summary

| Milestone | Target |
|---|---|
| M1 | Requirements finalized |
| M2 | Backend environment ready |
| M3 | Authentication complete |
| M4 | Knowledge management complete |
| M5 | Approval workflow complete |
| M6 | Search complete |
| M7 | Frontend integrated |
| M8 | MVP tested |
| M9 | Optional AI evaluation |
| M10 | Final submission |

## 6. MVP Completion Criteria

The mandatory MVP is complete when:

- Users can log in.
- Roles are enforced.
- Workers can submit knowledge.
- Users can save drafts.
- Supervisors can approve or reject submissions.
- Approved knowledge can be searched.
- Knowledge details can be viewed.
- Data persists in SQLite.
- Core functionality works without external paid services.
- Tests cover the major workflows.

## 7. GitHub Development Workflow

The team should use GitHub for version control and collaboration.

Suggested branch strategy:

```text
main
  |
  ├── develop
  |
  ├── feature/authentication
  ├── feature/knowledge-management
  ├── feature/approval-workflow
  ├── feature/search
  └── feature/frontend
```

Workflow:

1. Create an issue.
2. Assign the issue.
3. Create a feature branch.
4. Implement the change.
5. Test locally.
6. Open a pull request.
7. Review the code.
8. Merge into develop.
9. Merge stable releases into main.

## 8. Definition of Done

A feature is complete only when:

- Implementation is finished.
- Input validation is added.
- Relevant tests pass.
- Access permissions are checked.
- Code is committed.
- Documentation is updated.
- The feature has been reviewed.

## 9. Project Priority

Priority order:

1. Authentication.
2. Knowledge capture.
3. Knowledge approval.
4. Knowledge search.
5. Frontend integration.
6. Testing.
7. Optional AI.
8. Final report and presentation.

## 10. Important Development Rule

Do not introduce unnecessary technologies before the MVP is complete.

Avoid making the first version dependent on:

- Microservices.
- Kubernetes.
- Paid cloud services.
- Paid LLM APIs.
- Complex vector databases.
- Multi-agent frameworks.
- External industrial integrations.

A small, reliable, working application is more valuable than an unfinished complex architecture.
