# Ask-My-Docs

A local-first Retrieval-Augmented Generation (RAG) application for searching, exploring and querying personal document collections.

The initial implementation is being developed alongside the Medieval Smithing research project, with the intention of making academic papers, archaeological reports, historical documents and other research material searchable through natural language questions.

The project is also a learning exercise in Python, document processing, embeddings, vector databases and local language models.

## Goals

- Search local document collections using natural language.
- Support academic research papers, PDFs and Markdown documents.
- Retrieve relevant passages from original sources.
- Generate answers grounded in retrieved documents.
- Provide references to original documents and page numbers.
- Keep document storage and processing local.
- Avoid requiring external APIs or cloud services.
- Keep the architecture modular and extensible.

## Philosophy

Ask-My-Docs is intended to be a research assistant, not an independent source of truth.

Answers should be grounded in retrieved source material.

The application should:

- Identify the documents used to generate an answer.
- Preserve document provenance.
- Provide page or section references where possible.
- Distinguish source information from generated interpretations.
- Acknowledge when the available documents do not contain sufficient information.

## Initial Technology Stack

The initial implementation will use the following technologies:

| Component       | Technology            | Purpose                          |
| --------------- | --------------------- | -------------------------------- |
| Language        | Python                | Application logic                |
| PDF extraction  | PyMuPDF               | Extract PDF text                 |
| Embeddings      | Sentence Transformers | Convert text into vectors        |
| Vector database | ChromaDB              | Store and search document chunks |
| Local LLM       | Ollama                | Generate answers                 |
| Interface       | Streamlit             | Future graphical interface       |

The stack may change as the project develops.

All initial components are intended to run locally.

## Architecture

The application is divided into several logical components.

### 1. Document ingestion

Responsible for accepting documents and extracting their contents.

Initial supported formats:

- PDF
- Markdown
- Plain text

Future formats may include DOCX, HTML and EPUB.

### 2. Document processing

Responsible for:

- Text extraction and cleaning.
- Section and heading detection.
- Text chunking.
- Metadata extraction.
- Source identification.

### 3. Embeddings

Converts document chunks into numerical vector representations.

These vectors allow semantic similarity searches.

Embeddings will initially be generated using a locally running model.

### 4. Vector storage

Stores document embeddings and associated metadata.

The initial implementation will use ChromaDB.

### 5. Retrieval

Searches the vector database for passages relevant to a user's question.

Retrieved passages should retain their original source information.

### 6. Answer generation

Sends the question and retrieved passages to a local language model.

The model generates an answer based on the available context.

### 7. User interface

A simple interface will eventually allow users to:

- Add documents.
- Search the collection.
- Ask questions.
- Inspect retrieved passages.
- Follow source references.

## Development Milestones

Development is divided into independent milestones. Each milestone should produce a working and testable component.

### Phase 1: Environment and foundations

- [ ] Verify Python installation.
- [ ] Create a virtual environment.
- [ ] Establish project dependencies.
- [ ] Install and test Ollama.
- [ ] Select an initial embedding model.
- [ ] Establish the project structure.

**Goal:** A working local development environment.

### Phase 2: Document ingestion

- [ ] Implement PDF loading.
- [ ] Extract text using PyMuPDF.
- [ ] Preserve page numbers.
- [ ] Implement Markdown loading.
- [ ] Handle empty or unreadable documents.
- [ ] Test with an academic PDF.

**Goal:** Extract usable text and metadata from original research documents.

### Phase 3: Text processing

- [ ] Implement text cleaning.
- [ ] Implement text chunking.
- [ ] Preserve document boundaries.
- [ ] Preserve page and section references.
- [ ] Experiment with chunk sizes and overlap.
- [ ] Inspect generated chunks.

**Goal:** Produce meaningful, searchable document sections.

### Phase 4: Embeddings and vector storage

- [ ] Generate local embeddings.
- [ ] Install and configure ChromaDB.
- [ ] Store document chunks.
- [ ] Store associated metadata.
- [ ] Implement semantic similarity search.
- [ ] Test retrieval accuracy.

**Goal:** Search documents by meaning rather than exact keywords.

### Phase 5: RAG implementation

- [ ] Accept natural language questions.
- [ ] Retrieve relevant document chunks.
- [ ] Construct prompts using retrieved context.
- [ ] Connect to a local LLM through Ollama.
- [ ] Generate answers using retrieved material.
- [ ] Include source references.
- [ ] Handle questions without sufficient supporting material.

**Goal:** Ask questions about local documents and receive source-grounded answers.

### Phase 6: Evaluation

- [ ] Test factual accuracy.
- [ ] Test source attribution.
- [ ] Test page references.
- [ ] Test retrieval with different question formulations.
- [ ] Identify hallucinations.
- [ ] Evaluate chunking strategies.
- [ ] Evaluate retrieval quality.

**Goal:** Establish how reliably the application retrieves and represents source material.

### Phase 7: User interface

- [ ] Implement a Streamlit interface.
- [ ] Display generated answers.
- [ ] Display retrieved passages.
- [ ] Display source information.
- [ ] Add basic document management.
- [ ] Add search functionality.

**Goal:** Make the application usable without interacting with Python scripts directly.

### Phase 8: Expansion

Potential future improvements:

- [ ] Support DOCX and HTML.
- [ ] Support OCR for scanned PDFs.
- [ ] Improve metadata extraction.
- [ ] Add document collections.
- [ ] Support filtering by author, date and source.
- [ ] Experiment with hybrid keyword and semantic search.
- [ ] Implement reranking.
- [ ] Support multiple embedding models.
- [ ] Add document update and deletion handling.
- [ ] Improve answer evaluation.

## Project Structure

Proposed initial structure:

```
medieval-smithing/
├── docs
│   ├── seeds
│   ├── pdf/
│   ├── markdown/
│   └── text/
├── RAG
│   ├── database/
│   ├── requirements.txt
│   ├── README.md
│   ├── tests/
│   └── src/
│       ├── ingest.py
│       ├── embeddings.py
│       ├── retrieval.py
│       └── ask.py
├── .gitignore
└── README.md
```

## Privacy and Copyright

The application is designed for local document processing.

Original research documents may be subject to copyright and licensing restrictions.

Documents should not automatically be redistributed simply because they have been indexed.

The application should retain source information and allow document owners to manage their own collections.

No copyrighted research material should be committed to the public repository without appropriate permission.

## Learning Objectives

This project is also intended as a practical learning environment for:

- Python programming.
- Natural language processing.
- Text extraction and document processing.
- Vector embeddings.
- Semantic search.
- Vector databases.
- Retrieval-Augmented Generation.
- Local language models.
- Information retrieval and evaluation.

## Current Status

Early development / planning.

The initial implementation has not yet been completed.

The first objective is to establish a working local RAG pipeline using a small collection of PDF and Markdown documents.

## License

MIT
