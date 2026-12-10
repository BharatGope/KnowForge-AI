
# KnowForge AI — Final Report and Viva Preparation

## 1. Introduction

This document provides the proposed structure for the final-year project report, presentation, demonstration, and viva preparation.

The final academic submission should explain the problem, proposed solution, system design, implementation, testing, results, and future scope.

## 2. Final Project Report Structure

### Chapter 1: Introduction

Include:

- Background of the project.
- Introduction to industrial knowledge management.
- Problem statement.
- Motivation.
- Project objectives.
- Scope.
- Limitations.

### Chapter 2: Literature Review

Discuss:

- Knowledge management systems.
- Industrial knowledge preservation.
- Information retrieval.
- Search engines.
- Retrieval-Augmented Generation.
- Existing approaches and their limitations.

Compare relevant existing systems without making unsupported claims.

### Chapter 3: Requirement Analysis

Include:

- Functional requirements.
- Non-functional requirements.
- User roles.
- Use cases.
- Hardware requirements.
- Software requirements.
- Project constraints.

### Chapter 4: System Design

Include:

- System architecture.
- Module design.
- Data flow diagrams.
- Entity Relationship Diagram.
- Database schema.
- API design.
- UI wireframes.

### Chapter 5: Implementation

Explain:

- Technology stack.
- Backend implementation.
- Frontend implementation.
- Authentication.
- Knowledge management.
- Approval workflow.
- Search implementation.
- Optional AI/RAG implementation, if completed.

Include screenshots and relevant code snippets.

### Chapter 6: Testing and Evaluation

Include:

- Testing methodology.
- Unit testing.
- Integration testing.
- Functional test cases.
- Security testing.
- Search evaluation.
- Performance evaluation.
- Usability evaluation.
- AI evaluation, if implemented.

Present actual test results.

### Chapter 7: Results and Discussion

Discuss:

- Implemented features.
- Demonstration results.
- Search effectiveness.
- Performance.
- Security findings.
- Limitations.
- Comparison with project objectives.

Do not claim unmeasured performance or accuracy.

### Chapter 8: Conclusion and Future Scope

Include:

- Project summary.
- Objectives achieved.
- Key contributions.
- Current limitations.
- Future improvements.

### References

Include:

- Official technology documentation.
- Research papers.
- Relevant books.
- Open-source project documentation.

Use the citation style prescribed by the college.

### Appendices

Possible appendices:

- API endpoints.
- Database schema.
- Installation guide.
- Test cases.
- User manual.
- Additional screenshots.

## 3. Suggested Presentation Structure

A presentation of approximately 12–15 slides is recommended.

| Slide | Content |
|---|---|
| 1 | Project Title and Team |
| 2 | Problem Statement |
| 3 | Motivation |
| 4 | Objectives |
| 5 | Existing System and Limitations |
| 6 | Proposed System |
| 7 | System Architecture |
| 8 | Technology Stack |
| 9 | Database and Knowledge Lifecycle |
| 10 | Main Features |
| 11 | Application Screenshots |
| 12 | Testing and Evaluation |
| 13 | Results |
| 14 | Limitations and Future Scope |
| 15 | Conclusion and Thank You |

## 4. Demonstration Plan

The live demonstration should follow a simple sequence.

### Demonstration Step 1: Login

Show login using different user roles.

### Demonstration Step 2: Knowledge Submission

Log in as a worker and submit a sample knowledge record.

### Demonstration Step 3: Supervisor Review

Log in as a supervisor and approve the record.

### Demonstration Step 4: Knowledge Search

Log in as another authorized user and search for the approved record.

### Demonstration Step 5: Access Control

Show that a worker cannot access restricted administrative or review functionality.

### Demonstration Step 6: Optional AI

If implemented, ask a question and show retrieved source records.

The team should prepare a fallback demonstration using preloaded synthetic data in case of unexpected technical problems.

## 5. Viva Questions and Answers

### Q1. What is KnowForge AI?

KnowForge AI is an industrial knowledge management platform that captures, organizes, validates, and retrieves operational knowledge.

### Q2. What problem does it solve?

It addresses the loss and poor organization of practical industrial knowledge when experienced workers leave, change roles, or forget undocumented procedures.

### Q3. Who are the target users?

Workers, machine operators, maintenance technicians, supervisors, and administrators in manufacturing organizations.

### Q4. What is knowledge management?

Knowledge management is the process of capturing, organizing, storing, sharing, and using information and experience effectively.

### Q5. What is the difference between data, information, and knowledge?

- Data: Raw facts.
- Information: Organized and meaningful data.
- Knowledge: Understanding and experience used to make decisions or perform tasks.

### Q6. Why is KnowForge AI not just a chatbot?

Because its primary function is to preserve and manage validated industrial knowledge. The chatbot is only an optional interface for retrieving that knowledge.

### Q7. Why did you choose FastAPI?

FastAPI is a Python web framework that provides API development, input validation, automatic documentation, and asynchronous support.

### Q8. Why did you choose SQLite?

SQLite is lightweight, free, easy to configure, and suitable for a local academic prototype.

### Q9. What is RAG?

Retrieval-Augmented Generation combines information retrieval with language generation. It retrieves relevant information before generating an answer.

### Q10. What is the benefit of RAG?

It allows answers to be grounded in relevant knowledge records and provides sources that users can inspect.

### Q11. What is the difference between keyword search and semantic search?

Keyword search matches words or phrases. Semantic search attempts to identify meaning and related concepts even when exact words differ.

### Q12. What is SQLite FTS5?

FTS5 is SQLite's full-text search extension that supports efficient text indexing and searching.

### Q13. Why is supervisor approval necessary?

It helps prevent incorrect, incomplete, or unsafe information from becoming part of the approved knowledge base.

### Q14. What is Role-Based Access Control?

RBAC restricts application functionality based on the role assigned to a user.

### Q15. What is the knowledge lifecycle?

The knowledge lifecycle describes how information is captured, reviewed, approved, stored, retrieved, updated, and archived.

### Q16. What happens if the AI cannot find relevant knowledge?

The system should communicate that sufficient approved evidence is unavailable rather than inventing an operational answer.

### Q17. Does the project require an internet connection?

The core application can run locally without internet access once dependencies are installed. Optional external integrations may require connectivity.

### Q18. Does the project require paid APIs?

No. The mandatory MVP uses free and open-source technologies and does not require paid AI services.

### Q19. What is the main limitation of the project?

The quality of retrieved information depends on the completeness and accuracy of the knowledge records. The initial system is also a prototype and is not certified for safety-critical industrial deployment.

### Q20. What are the future enhancements?

Multilingual support, voice-based knowledge capture, semantic search, local AI models, document extraction, and advanced knowledge analytics.

## 6. Additional Technical Viva Questions

### Q21. What is REST API?

REST is an architectural style for designing networked applications using standard HTTP methods and resource-oriented endpoints.

### Q22. What is JSON?

JSON is a lightweight data-interchange format commonly used for communication between frontend and backend systems.

### Q23. What is an API endpoint?

An API endpoint is a specific URL through which a client accesses a backend operation or resource.

### Q24. What is database normalization?

Database normalization organizes database tables to reduce unnecessary duplication and improve data integrity.

### Q25. What is a primary key?

A primary key uniquely identifies each record in a database table.

### Q26. What is a foreign key?

A foreign key establishes a relationship between tables by referencing another table's key.

### Q27. What is unit testing?

Unit testing verifies the correctness of individual functions or components.

### Q28. What is integration testing?

Integration testing checks whether multiple components work correctly together.

### Q29. What is precision in information retrieval?

Precision measures the proportion of retrieved records that are relevant.

### Q30. What is recall in information retrieval?

Recall measures the proportion of all relevant records that the system successfully retrieves.

## 7. Final Submission Checklist

- [ ] Final source code.
- [ ] README and installation instructions.
- [ ] Project report.
- [ ] Software Requirements Specification.
- [ ] Product Requirements Document.
- [ ] System architecture diagrams.
- [ ] Database design.
- [ ] API documentation.
- [ ] Test cases and test report.
- [ ] Screenshots.
- [ ] Presentation slides.
- [ ] Live demonstration.
- [ ] Team contribution details.
- [ ] References and appendices.

## 8. Important Academic Guidelines

- Do not claim features that were not implemented.
- Do not invent evaluation results.
- Clearly identify optional features.
- Use synthetic data only as demonstration data.
- Cite external research and documentation.
- Maintain honest individual contribution records.
- Be prepared to explain the complete system, not just assigned modules.

## 9. Conclusion

The final report and presentation should demonstrate how KnowForge AI addresses industrial knowledge loss through structured knowledge capture, human validation, persistent storage, and efficient retrieval.
