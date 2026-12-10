
# KnowForge AI — Evaluation Plan

## 1. Introduction

This document defines how KnowForge AI will be evaluated after implementation.

The evaluation will measure functional correctness, usability, search effectiveness, performance, security, and the usefulness of optional AI functionality.

All results must be based on actual testing and documented evidence.

## 2. Evaluation Objectives

The evaluation aims to determine whether:

1. Users can capture and preserve operational knowledge.
2. Supervisors can validate submitted knowledge.
3. Approved knowledge can be retrieved efficiently.
4. Role-based permissions work correctly.
5. The application performs reliably.
6. The application can operate without paid services.
7. Optional AI functionality improves knowledge retrieval.

## 3. Evaluation Areas

| Area | Evaluation Focus |
|---|---|
| Functional | Core features work correctly. |
| Usability | Users can navigate and operate the system. |
| Search | Relevant knowledge is retrieved. |
| Performance | Response time and stability. |
| Security | Authentication and authorization. |
| AI/RAG | Answer quality and source accuracy, if implemented. |
| Cost | No mandatory paid infrastructure. |

## 4. Functional Evaluation

The following workflows must be demonstrated:

### Workflow 1: Knowledge Capture

1. Worker logs in.
2. Worker submits a knowledge record.
3. System validates the input.
4. System stores the record.
5. Record enters the pending review queue.

Expected result: Knowledge is stored successfully with PENDING status.

### Workflow 2: Knowledge Approval

1. Supervisor logs in.
2. Supervisor opens the review queue.
3. Supervisor selects a submission.
4. Supervisor reviews the content.
5. Supervisor approves or rejects the record.

Expected result: The decision is stored and reflected in the record status.

### Workflow 3: Knowledge Retrieval

1. Worker logs in.
2. Worker opens the search page.
3. Worker enters a keyword.
4. System searches approved knowledge.
5. Relevant records are displayed.

Expected result: The user can retrieve relevant approved information.

### Workflow 4: Access Control

1. Worker logs in.
2. Worker attempts to access an administrator endpoint.
3. Backend checks permissions.
4. System denies the request.

Expected result: Unauthorized access is prevented.

## 5. Search Evaluation

Search effectiveness will be measured using a manually prepared test dataset.

### Dataset

Prepare at least 30–50 sample knowledge records for initial testing.

Each record should include:

- Unique ID.
- Title.
- Description.
- Category.
- Machine name where applicable.
- Tags.
- Approval status.

The dataset should include realistic variations in wording.

### Query Dataset

Prepare at least 20 test questions or search queries.

Each query should have manually identified relevant records.

Example:

| Query | Expected Relevant Knowledge |
|---|---|
| Machine overheating | Machine overheating issue |
| Cooling problem | Cooling system inspection |
| Production quality | Quality control procedure |
| Equipment maintenance | Maintenance checklist |
| Unusual machine noise | Machine noise troubleshooting |

### Evaluation Metrics

**Precision**

Measures how many retrieved records are relevant.

\[
Precision = \frac{Relevant\ Retrieved}{Total\ Retrieved}
\]

**Recall**

Measures how many relevant records were successfully retrieved.

\[
Recall = \frac{Relevant\ Retrieved}{Total\ Relevant}
\]

**F1 Score**

Balances precision and recall.

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision + Recall}
\]

**Response Time**

Measures the time taken to return search results.

Record average response time across repeated test queries.

### Proposed Initial Targets

| Metric | Proposed Target |
|---|---|
| Search precision | 75% or higher |
| Search recall | 70% or higher |
| Basic search response | Under 1 second |
| Core workflow success | 100% of critical test cases |
| Unauthorized access prevention | All defined access tests pass |

These are proposed project targets, not measured results. Final values must be reported honestly.

## 6. Usability Evaluation

The application should be tested by team members and, if possible, a small group of external users.

Suggested evaluation criteria:

- Ease of login.
- Ease of submitting knowledge.
- Ease of searching.
- Clarity of approval status.
- Navigation.
- Error message clarity.
- Mobile responsiveness.

A simple five-point rating scale can be used:

| Score | Meaning |
|---|---|
| 1 | Very Poor |
| 2 | Poor |
| 3 | Average |
| 4 | Good |
| 5 | Excellent |

The average score can be calculated for each usability criterion.

## 7. Performance Evaluation

Measure:

- Login response time.
- Knowledge submission response time.
- Search response time.
- Dashboard loading time.
- Database query time.

Test using different dataset sizes, such as:

- 50 records.
- 100 records.
- 500 records.
- 1,000 records.

These are proposed test sizes, not claims about current system capacity.

## 8. Security Evaluation

Test the following:

- Invalid login attempts.
- Access to restricted APIs.
- Unauthorized knowledge modification.
- Unauthorized approval actions.
- Session invalidation.
- Input validation.
- Password hash protection.
- SQL injection resistance.

Record test results and evidence.

## 9. Optional AI Evaluation

If the RAG module is implemented, evaluate:

### Retrieval Quality

Does the system retrieve the correct approved knowledge?

### Answer Correctness

Does the generated answer match the retrieved information?

### Source Accuracy

Are the displayed sources actually relevant to the answer?

### Groundedness

Does the answer avoid unsupported statements?

### Insufficient Evidence Handling

Does the assistant refuse to give an unsupported operational answer?

The evaluation should use manually reviewed questions and expected answers.

AI evaluation must be reported separately from keyword search evaluation.

## 10. Cost Evaluation

The team must verify that the following features work without paid services:

- User authentication.
- Knowledge submission.
- Knowledge approval.
- Knowledge retrieval.
- Search.
- Dashboard.

The project should not require a paid API key, paid hosting account, or paid database.

## 11. Evaluation Evidence

The final report should include:

- Screenshots.
- Test case execution results.
- Search evaluation table.
- Performance measurements.
- Usability feedback.
- Security test results.
- Optional AI evaluation results.
- Known limitations.

## 12. Final Evaluation Report

The final evaluation report should contain:

1. Evaluation methodology.
2. Testing environment.
3. Dataset description.
4. Functional test results.
5. Search metrics.
6. Performance measurements.
7. Security findings.
8. Usability results.
9. AI results, if implemented.
10. Limitations and future improvements.

## 13. Conclusion

The evaluation will establish whether KnowForge AI successfully preserves, validates, and retrieves industrial knowledge.

The project will be considered successful when the core workflows operate reliably, permissions are enforced, and approved knowledge can be retrieved without mandatory paid infrastructure.
