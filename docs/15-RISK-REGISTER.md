
# KnowForge AI — Risk Register

## 1. Introduction

This document identifies potential risks that may affect the development, implementation, testing, and delivery of KnowForge AI.

The purpose is to identify risks early and define mitigation strategies.

## 2. Risk Assessment Method

Each risk is evaluated using:

- Probability: Likelihood of the risk occurring.
- Impact: Effect on the project if the risk occurs.

### Risk Levels

| Score | Risk Level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

Risk Score = Probability × Impact.

Both probability and impact are rated from 1 to 5.

## 3. Identified Risks

| ID | Risk | Probability | Impact | Score |
|---|---|---:|---:|---:|
| R01 | Development delays | 4 | 4 | 16 |
| R02 | Unequal team contribution | 3 | 4 | 12 |
| R03 | Integration conflicts | 4 | 4 | 16 |
| R04 | Database design problems | 3 | 4 | 12 |
| R05 | AI model hardware limitations | 4 | 3 | 12 |
| R06 | Inaccurate AI-generated answers | 3 | 5 | 15 |
| R07 | Search produces irrelevant results | 3 | 3 | 9 |
| R08 | Data loss or database corruption | 2 | 5 | 10 |
| R09 | Unauthorized access | 3 | 5 | 15 |
| R10 | Scope expansion | 4 | 4 | 16 |
| R11 | Insufficient testing | 3 | 4 | 12 |
| R12 | Academic submission delays | 3 | 5 | 15 |
| R13 | External API or service dependency | 3 | 4 | 12 |
| R14 | Lack of realistic industrial data | 4 | 3 | 12 |

## 4. Risk Mitigation Strategies

### R01: Development Delays

**Mitigation:**
- Follow the 16-week roadmap.
- Divide work into smaller tasks.
- Track progress through GitHub Issues.
- Complete core functionality before optional features.

### R02: Unequal Team Contribution

**Mitigation:**
- Assign clear responsibilities.
- Maintain GitHub contribution records.
- Conduct regular team meetings.
- Review task completion.

### R03: Integration Conflicts

**Mitigation:**
- Establish common API contracts.
- Use feature branches.
- Integrate modules regularly.
- Conduct code reviews.

### R04: Database Design Problems

**Mitigation:**
- Finalize the schema before major implementation.
- Use foreign key constraints.
- Test database operations.
- Maintain backup copies.

### R05: AI Model Hardware Limitations

**Mitigation:**
- Keep AI optional.
- Complete keyword search first.
- Evaluate local models only when hardware permits.
- Avoid making the project dependent on GPU resources.

### R06: Inaccurate AI-Generated Answers

**Mitigation:**
- Retrieve approved knowledge before answer generation.
- Display source records.
- Use insufficient-evidence responses.
- Never automatically approve generated content.
- Clearly label AI-generated drafts.

### R07: Irrelevant Search Results

**Mitigation:**
- Use SQLite FTS5.
- Improve query processing.
- Prepare a manually verified search dataset.
- Evaluate precision and recall.

### R08: Data Loss

**Mitigation:**
- Provide manual backups.
- Test database restoration.
- Avoid editing the only database copy.
- Keep real data out of public Git repositories.

### R09: Unauthorized Access

**Mitigation:**
- Implement authentication.
- Enforce backend role permissions.
- Hash passwords.
- Protect sessions.
- Test restricted endpoints.

### R10: Scope Expansion

**Mitigation:**
- Freeze MVP requirements.
- Treat advanced features as optional.
- Review proposed changes before implementation.
- Prioritize academic deliverables.

### R11: Insufficient Testing

**Mitigation:**
- Write tests alongside implementation.
- Test important user workflows.
- Perform regression testing.
- Record defects and resolutions.

### R12: Academic Submission Delays

**Mitigation:**
- Prepare documentation throughout development.
- Maintain regular backups of reports.
- Complete the MVP before optional AI.
- Reserve time for presentation and viva preparation.

### R13: External Service Dependency

**Mitigation:**
- Avoid mandatory paid services.
- Run the core application locally.
- Use local storage and SQLite.
- Keep external integrations optional.

### R14: Lack of Realistic Industrial Data

**Mitigation:**
- Prepare synthetic sample knowledge records.
- Use clearly labeled demonstration data.
- Seek permission before using real industrial information.
- Do not present synthetic data as actual factory records.

## 5. Risk Monitoring

The team should review risks at least once per week.

For each risk, record:

- Current status.
- Probability.
- Impact.
- Mitigation progress.
- Responsible member.
- New actions required.

## 6. Risk Ownership

| Risk Category | Responsible Member |
|---|---|
| Project schedule | Member 1 |
| Backend and database | Members 1 and 2 |
| Frontend integration | Member 3 |
| AI and testing | Member 4 |
| Security | Members 1 and 4 |
| Final documentation | All members |

## 7. Risk Review Schedule

- Weekly: Review active risks.
- After every milestone: Reassess technical risks.
- Before final submission: Review all unresolved risks.

## 8. Conclusion

The main project risks are development delays, integration problems, scope expansion, and optional AI limitations.

These risks can be controlled through modular development, clear team responsibilities, regular testing, and prioritization of the zero-cost MVP.
