
# KnowForge AI — AI and RAG Design

## 1. Introduction

KnowForge AI aims to preserve industrial knowledge and make it easily accessible through intelligent search and AI-assisted question answering.

The AI module will use Retrieval-Augmented Generation (RAG) to generate answers based on approved knowledge records.

AI functionality will be optional. The core application must work without paid APIs, external AI services, or internet access.

## 2. Objectives

The AI module should:

1. Help users find relevant industrial knowledge.
2. Understand natural-language questions.
3. Retrieve relevant approved knowledge.
4. Generate answers using retrieved information.
5. Display the sources used for each answer.
6. Avoid generating unsupported operational instructions.
7. Assist supervisors in preparing draft SOPs.

## 3. AI Development Strategy

Development will happen in three stages.

### Stage 1: Intelligent Keyword Search

This is the mandatory MVP.

Features:
- Keyword search.
- Search by machine name.
- Search by category.
- Search by tags.
- Relevance-based result ranking.

Technology:
- SQLite FTS5.
- Python.
- FastAPI.

No AI model or API is required.

### Stage 2: Optional Semantic Search

Semantic search helps identify records based on meaning rather than exact keyword matching.

Example:

User query:
"Why is the machine becoming too hot?"

Relevant knowledge:
"Equipment overheating during extended operation."

Possible technologies:
- Sentence Transformers.
- Local embedding models.
- NumPy.
- SQLite for storing embedding metadata.

This stage is optional and depends on available hardware.

### Stage 3: Optional RAG Assistant

RAG combines document retrieval with a language model.

The system will:

1. Accept a user question.
2. Search approved knowledge.
3. Select relevant records.
4. Provide retrieved information to an LLM.
5. Generate an answer using the retrieved context.
6. Display the sources.
7. Return an insufficient-evidence response when necessary.

## 4. RAG Architecture

```mermaid
flowchart TD
    A[User Question] --> B[Query Processing]
    B --> C[Knowledge Retrieval]
    C --> D[Approved Knowledge Records]
    D --> E[Context Selection]
    E --> F[Optional Local LLM]
    F --> G[Generated Answer]
    G --> H[Source References]
    H --> I[User Interface]
```

If no local LLM is available, the application must still display relevant retrieved knowledge records.

## 5. Knowledge Processing Pipeline

The proposed knowledge pipeline:

```text
Raw Knowledge
      |
      v
Input Validation
      |
      v
Structured Knowledge Record
      |
      v
Supervisor Review
      |
      v
Approved Knowledge
      |
      v
Search Index
      |
      v
Retrieval / RAG
      |
      v
Answer with Sources
```

Only approved knowledge is eligible for general retrieval.

## 6. Knowledge Representation

Each knowledge record should contain:

- Record ID.
- Title.
- Description.
- Category.
- Machine information.
- Procedure steps.
- Tags.
- Approval status.
- Author.
- Approval date.

This structured information will form the knowledge base.

## 7. Retrieval Strategy

The initial retrieval strategy will use SQLite FTS5.

Search ranking may consider:

- Title matches.
- Description matches.
- Tag matches.
- Machine name matches.
- Category matches.

The system should return a limited number of relevant records.

Future semantic retrieval may use cosine similarity between embeddings.

## 8. Answer Generation Rules

The AI assistant must follow these rules:

1. Use retrieved approved knowledge as the primary evidence.
2. Never claim that unsupported information is verified.
3. Display the source record IDs and titles.
4. Clearly communicate uncertainty.
5. Return an insufficient-evidence message when appropriate.
6. Never automatically approve AI-generated knowledge.
7. Never issue instructions that bypass established safety procedures.
8. Do not control machines or industrial equipment.

## 9. Example Interaction

**User Question:**

"What should I check if a machine overheats?"

**Retrieved Knowledge:**

- Machine overheating issue.
- Cooling system inspection procedure.
- Maintenance reporting procedure.

**Expected Assistant Response:**

"Based on the approved knowledge records, the cooling system should be inspected and the issue should be reported to the maintenance supervisor. Follow the machine-specific shutdown and safety procedures before inspection."

**Sources:**
- Machine overheating issue.
- Cooling system inspection procedure.

If no relevant approved knowledge exists, the assistant should say:

"I could not find sufficient approved knowledge to answer this question. Please contact your supervisor or authorized technician."

## 10. Local AI Options

Possible technologies for future experimentation:

| Technology | Purpose |
|---|---|
| Ollama | Running local language models |
| Sentence Transformers | Text embeddings |
| FAISS | Similarity search |
| Hugging Face Transformers | Local model inference |

These are optional technologies. They should only be introduced when the MVP is complete and the team's hardware can support them.

## 11. Cost Strategy

Mandatory AI cost: ₹0.

The application must not depend on:
- Paid OpenAI API usage.
- Paid Gemini API usage.
- Paid cloud AI services.
- Paid vector databases.
- Paid AI hosting.

Local AI can be evaluated using freely available models, subject to their licenses and hardware requirements.

## 12. AI Evaluation

The optional AI module can be evaluated using:

- Retrieval relevance.
- Answer correctness.
- Source accuracy.
- Unsupported-answer rate.
- Response time.

The team should prepare a manually verified set of questions and expected source records.

## 13. Limitations

- Local models may require substantial RAM.
- Generated answers may contain errors.
- Poor-quality knowledge produces poor retrieval.
- Keyword search may miss semantically similar questions.
- AI responses must not replace trained industrial personnel.

## 14. Future Improvements

- Multilingual question answering.
- Voice-based queries.
- Speech-to-text knowledge capture.
- Image-based maintenance knowledge.
- Automatic SOP draft generation.
- Semantic search.
- Knowledge relationship graphs.

These improvements are outside the mandatory MVP.
