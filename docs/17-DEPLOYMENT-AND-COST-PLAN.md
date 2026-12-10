
# KnowForge AI — Deployment and Cost Plan

## 1. Introduction

This document describes the deployment approach and cost-management strategy for KnowForge AI.

The primary requirement is that the complete MVP must be developed, tested, and demonstrated without mandatory financial expenditure.

## 2. Deployment Objectives

- Enable local application execution.
- Avoid paid infrastructure.
- Keep setup simple.
- Support offline operation for core features.
- Make installation reproducible.
- Provide database backup and recovery.
- Allow future migration to a larger deployment environment.

## 3. Deployment Strategy

The initial version will use local deployment.

The application will run on a laptop or desktop computer.

Architecture:

```mermaid id="z8jqqp"
flowchart TD
    A[User] --> B[Web Browser]
    B --> C[FastAPI Application]
    C --> D[(SQLite Database)]
    C --> E[SQLite FTS5 Search]
    C --> F[Optional Local AI]
```

No cloud server is required for the MVP.

## 4. Technology and Cost Plan

| Component | Technology | Mandatory Cost |
|---|---|---:|
| Programming Language | Python | ₹0 |
| Backend | FastAPI | ₹0 |
| Frontend | HTML, CSS, JavaScript | ₹0 |
| Database | SQLite | ₹0 |
| Search | SQLite FTS5 | ₹0 |
| Version Control | Git | ₹0 |
| Source Hosting | GitHub Free | ₹0 |
| Testing | Pytest | ₹0 |
| API Documentation | FastAPI Swagger UI | ₹0 |
| Editor | VS Code | ₹0 |
| Optional Local AI | Open-source models and tools | ₹0 license cost where applicable |

Hardware, electricity, and internet access may have indirect costs. These are not included in the software cost estimate.

## 5. Local Development Requirements

Suggested minimum environment:

- Windows, Linux, or macOS.
- Python 3.11 or later, subject to dependency compatibility.
- 4 GB RAM minimum for the core application.
- A modern web browser.
- Git.
- Basic command-line access.

More RAM may be required for optional local AI models.

## 6. Installation Procedure

### Step 1: Clone Repository

```bash
git clone https://github.com/BharatGope/KnowForge-AI.git
cd KnowForge-AI
```

### Step 2: Create Virtual Environment

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Copy `.env.example` to `.env`.

Set required configuration values, including a strong application secret.

Never commit `.env` to GitHub.

### Step 5: Initialize Database

```bash
python -m app.database.init_db
```

The exact command may be adjusted to match the implemented initialization module.

### Step 6: Start Application

```bash
uvicorn app.main:app --reload
```

### Step 7: Open Application

Application:

`http://127.0.0.1:8000`

API Documentation:

`http://127.0.0.1:8000/docs`

## 7. Production-Like Local Execution

For a demonstration:

- Disable development reload mode.
- Use a strong secret.
- Create administrator credentials securely.
- Use a stable local database path.
- Back up the database.
- Do not expose the application publicly without additional security configuration.

## 8. Optional Free Hosting

Hosting is not required for the final-year project.

If public access is needed, the team may evaluate free-tier services.

However:

- Free-tier availability may change.
- Free plans may have usage restrictions.
- Some services require payment details.
- Applications may sleep or become unavailable.
- External hosting must not be required for the core demonstration.

The team should prefer local demonstration over dependence on an uncertain free hosting plan.

## 9. Optional Local AI Deployment

If AI functionality is implemented, local inference may be evaluated using tools such as Ollama.

This is optional.

The core application must continue working if:

- No AI model is installed.
- The machine has insufficient memory.
- Internet access is unavailable.
- AI inference fails.

## 10. Backup Strategy

The team should:

1. Keep the SQLite database inside the configured data directory.
2. Create manual backups.
3. Test restoring a backup.
4. Avoid committing real data to GitHub.
5. Use synthetic demonstration data in the public repository.

For a live database, use SQLite's backup mechanism rather than blindly copying an actively changing database file.

## 11. Cost Estimation

### Mandatory Software Cost

| Item | Estimated Cost |
|---|---:|
| Python | ₹0 |
| FastAPI | ₹0 |
| SQLite | ₹0 |
| Frontend Technologies | ₹0 |
| GitHub Free | ₹0 |
| Testing Tools | ₹0 |
| Documentation Tools | ₹0 |
| Cloud Hosting | Not Required |
| Paid AI API | Not Required |
| Paid Database | Not Required |
| **Total Mandatory Software Cost** | **₹0** |

### Important Clarification

₹0 refers to mandatory software and infrastructure expenditure for the MVP.

It does not mean that electricity, existing computer hardware, optional internet access, or future production deployment have no cost.

## 12. Deployment Acceptance Criteria

- Application starts successfully.
- Database initializes correctly.
- Users can log in.
- Knowledge can be submitted.
- Supervisors can approve submissions.
- Approved knowledge can be searched.
- Application works without paid APIs.
- Database backup and restoration are tested.
- Installation instructions are documented.

## 13. Future Deployment Options

If the project is extended beyond the academic prototype, possible options include:

- On-premises deployment.
- PostgreSQL.
- Docker packaging.
- Internal organizational server.
- Secure cloud hosting.
- Centralized document storage.

These are future possibilities and not mandatory project dependencies.
