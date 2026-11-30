# DocuMind

> **Status: 🚧 Under active development.** This project is in its early stages. Nothing described below as "planned" is implemented yet.

DocuMind is a document-grounded question answering platform built on Retrieval-Augmented Generation (RAG). Its goal is not just to answer questions about documents, but to make every answer **traceable**, every improvement **measurable**, and the system's behavior **explainable**.

## Core Principles

- **Traceable answers:** every answer should link back to a real document chunk, and the system should abstain when evidence is insufficient.
- **Measured improvements:** retrieval changes are compared against a fixed evaluation dataset instead of being judged by feel.
- **Observable pipeline:** when an answer is poor, it should be possible to see which stage caused it.
- **Replaceable components:** models and vector stores sit behind interfaces so they can be swapped without rewriting the core.

## Roadmap

| Milestone | Focus | Status |
|-----------|-------|--------|
| M0 | Project foundation, domain models, configuration | 🚧 In progress |
| M1 | First end-to-end RAG slice (ingest → retrieve → answer with sources) | ⏳ Planned |
| M2 | Document management (job status, hashing, delete, error handling) | ⏳ Planned |
| M3 | Retrieval baselines: Dense vs BM25 vs Hybrid | ⏳ Planned |
| M4 | Automated evaluation and regression reports | ⏳ Planned |
| M5 | Structured logging and timing | ⏳ Planned |
| M6 | Docker, CI, and full documentation | ⏳ Planned |

## Planned Stack

Subject to change as the project evolves.

- Python, FastAPI, Pydantic
- Local embedding model and local LLM
- Vector store (Qdrant or Chroma, to be decided)
- SQLite for document and job state
- Pytest, Docker, GitHub Actions

## Getting Started

Setup instructions will be added once the first working slice (M1) is ready.

## Contributing

The project is not yet open for contributions. This section will be updated as it matures.

## License

To be decided.