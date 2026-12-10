# KnowForge AI

**Preserving Industrial Knowledge. Making Experience Accessible.**

KnowForge AI is an industrial knowledge management platform designed to capture, organize, preserve, and retrieve practical knowledge from workers, technicians, and supervisors.

It aims to reduce knowledge loss by converting individual experience and operational information into structured, searchable, and reusable knowledge.

## Overview

In industrial environments, valuable knowledge is often stored in the experience of individual workers. When experienced employees leave, change roles, or retire, important operational knowledge can be lost.

KnowForge AI addresses this problem through a structured knowledge management workflow:

1. **Capture:** Record operational knowledge and practical experience.
2. **Organize:** Structure information into categories, machines, procedures, and tags.
3. **Validate:** Allow authorized supervisors to review and approve submissions.
4. **Preserve:** Store approved knowledge in a centralized knowledge base.
5. **Retrieve:** Search and access relevant information when needed.
6. **Assist:** Support intelligent knowledge retrieval and optional AI-powered question answering.

## Core Features

- User authentication and role-based access.
- Knowledge submission and draft management.
- Supervisor approval and review workflow.
- Categorized industrial knowledge records.
- Machine-related knowledge management.
- Full-text knowledge search.
- Knowledge history and status tracking.
- Optional AI-powered retrieval and RAG.
- Simple and responsive web interface.

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Search | SQLite FTS5 |
| AI / RAG | Optional local models and retrieval tools |
| Version Control | Git and GitHub |
| Testing | Pytest |

The core application is designed to run locally without requiring paid APIs, cloud services, or external infrastructure.

## Project Structure

```text
KnowForge-AI/
│
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   ├── ai/
│   └── templates/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── data/
│
├── tests/
│
├── docs/
│   └── decisions/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*Note: This is the proposed project structure. Directories and files will be added as implementation progresses.*

## Documentation Guide

The `docs/` directory contains the project's requirements, design decisions, development plans, and technical specifications.

| File | Purpose |
|---|---|
| `00-PROJECT-CHARTER.md` | Project introduction, vision, objectives, and scope |
| `01-PROBLEM-STATEMENT.md` | Problem background and motivation |
| `02-PRODUCT-REQUIREMENTS-DOCUMENT.md` | Product requirements and expected functionality |
| `03-SOFTWARE-REQUIREMENTS-SPECIFICATION.md` | Functional and non-functional requirements |
| `04-SCOPE-AND-FEATURES.md` | MVP scope and feature priorities |
| `05-USER-STORIES-AND-USE-CASES.md` | User roles, stories, and workflows |
| `06-SYSTEM-ARCHITECTURE.md` | System architecture and component design |
| `07-DATABASE-DESIGN.md` | Database schema and relationships |
| `08-API-SPECIFICATION.md` | Backend API endpoints and request formats |
| `09-UI-UX-REQUIREMENTS.md` | Interface and user experience requirements |
| `10-AI-AND-RAG-DESIGN.md` | AI, retrieval, and RAG architecture |
| `11-SECURITY-AND-PRIVACY.md` | Security and privacy requirements |
| `12-TESTING-STRATEGY.md` | Testing methods and test cases |
| `13-DEVELOPMENT-ROADMAP.md` | Development phases and milestones |
| `14-TEAM-RESPONSIBILITIES.md` | Team roles and responsibilities |
| `15-RISK-REGISTER.md` | Project risks and mitigation strategies |
| `16-EVALUATION-PLAN.md` | Evaluation metrics and testing methodology |
| `17-DEPLOYMENT-AND-COST-PLAN.md` | Local setup, deployment, and cost strategy |
| `18-FINAL-REPORT-AND-VIVA.md` | Report structure and presentation guidance |
| `19-GLOSSARY.md` | Technical terms and definitions |

### Architecture Decisions

The `docs/decisions/` directory contains Architecture Decision Records (ADRs).

- `ADR-001-TECHNOLOGY-STACK.md` — Documents the selected technology stack and the reasons behind the choices.

**Recommended reading order:** Start with the Project Charter, Problem Statement, PRD, SRS, and Scope before exploring the architecture and implementation documents.

## Getting Started

### Prerequisites

Install the following tools before contributing:

- Python 3.11 or later, subject to project dependency compatibility.
- Git.
- Visual Studio Code or another code editor.
- A modern web browser.

### 1. Fork the Repository

If you are an external contributor, fork the repository on GitHub first.

Repository:

https://github.com/BharatGope/KnowForge-AI

### 2. Clone the Repository

```bash
git clone https://github.com/BharatGope/KnowForge-AI.git
cd KnowForge-AI
```

If you are contributing through your own fork, clone your fork's URL instead.

### 3. Configure Git

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Use the email associated with your GitHub account.

### 4. Create a Virtual Environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 5. Install Dependencies

Once `requirements.txt` is available:

```bash
pip install -r requirements.txt
```

If dependencies have not yet been added, wait for the project's dependency list before installing packages individually.

### 6. Configure Environment Variables

Create a local `.env` file using the example configuration:

```powershell
Copy-Item .env.example .env
```

Update the values as required by the application.

Never commit `.env`, credentials, API keys, or other secrets to GitHub.

### 7. Initialize the Database

Once the database initialization module is implemented:

```bash
python -m app.database.init_db
```

### 8. Run the Application

Once the backend entry point is available:

```bash
uvicorn app.main:app --reload
```

Open the application:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

*The application commands above describe the planned setup. They will become executable as the corresponding implementation files are added.*

## Contributing

Contributions, improvements, bug reports, and suggestions are welcome.

Please follow the contribution workflow below.

### 1. Check Existing Issues

Before starting work:

- Check existing GitHub Issues.
- Look for tasks marked as available.
- Avoid duplicating ongoing work.
- Discuss major changes before implementation.

### 2. Create a Feature Branch

Do not directly work on the `main` branch.

```bash
git checkout main
git pull origin main
git checkout -b feature/your-feature-name
```

Suggested branch naming:

| Type | Example |
|---|---|
| Feature | `feature/knowledge-search` |
| Bug Fix | `fix/login-validation` |
| Documentation | `docs/update-readme` |
| Testing | `test/knowledge-api` |
| Refactoring | `refactor/database-module` |

### 3. Make Your Changes

- Follow the existing project structure.
- Write clean and readable code.
- Keep changes focused.
- Add or update tests where necessary.
- Update documentation when functionality changes.
- Avoid introducing unnecessary dependencies.

### 4. Test Your Changes

Run the test suite:

```bash
pytest
```

Ensure that relevant tests pass before submitting your changes.

### 5. Commit Your Changes

Use meaningful commit messages.

```bash
git add .
git commit -m "feat: add knowledge search functionality"
```

Examples:

```text
feat: add user authentication
fix: resolve knowledge submission validation
test: add search API tests
docs: update installation instructions
refactor: simplify database operations
```

### 6. Push Your Branch

```bash
git push origin feature/your-feature-name
```

### 7. Open a Pull Request

On GitHub:

1. Open the KnowForge AI repository or your fork.
2. Select your pushed branch.
3. Create a Pull Request.
4. Explain what you changed and why.
5. Reference the related issue, if applicable.
6. Wait for review and address requested changes.

All contributions should be reviewed before merging into `main`.

## Development Guidelines

- Keep the implementation simple and maintainable.
- Follow the documented system architecture.
- Use consistent naming conventions.
- Validate user inputs.
- Enforce backend authorization.
- Never store passwords in plain text.
- Keep AI-generated content separate from approved knowledge.
- Include source references for AI-generated answers.
- Do not introduce paid services as mandatory dependencies.
- Write tests for important functionality.

## Testing

The project uses Pytest for automated testing.

Run all tests:

```bash
pytest
```

Run tests with verbose output:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_knowledge.py -v
```

Additional testing instructions will be documented as the test suite develops.

## Project Principles

1. **Knowledge First:** Preserve practical industrial knowledge.
2. **Human Validation:** Important knowledge must be reviewed before approval.
3. **Simplicity:** Prefer maintainable solutions over unnecessary complexity.
4. **Accessibility:** Keep the platform easy to use.
5. **Privacy:** Protect user information and organizational knowledge.
6. **Transparency:** AI-generated answers should identify their supporting sources.
7. **Cost Efficiency:** Keep the core application free to develop and operate.
8. **Reliability:** Prioritize accurate retrieval and dependable workflows.

## License

The project license and contribution terms should be followed as specified in the repository's `LICENSE` file.

If no license has been added yet, the repository maintainers should decide and add one before accepting contributions under an open-source license.

## Contact and Links

**Repository:**  
https://github.com/BharatGope/KnowForge-AI

For questions, suggestions, bug reports, and feature discussions, please use GitHub Issues or Discussions where available.

---

**KnowForge AI — Turning Industrial Experience into Reusable Knowledge.**