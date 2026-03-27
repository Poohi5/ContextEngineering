# Context Engineering for Efficient LLM Workflows

## 1. Problem Statement

Large Language Models (LLMs) are powerful but have strict context window and token limitations. When building agentic workflows or complex AI applications, providing the right context to the LLM is critical for:
- Reducing token usage and cost
- Improving response quality and relevance
- Ensuring scalability as data grows

Context engineering addresses the challenge of selecting, structuring, and delivering only the most relevant information to the LLM, avoiding unnecessary or redundant data.

## 2. Technology Used: Page Index & Vectorless RAG

- **Page Index**: Documents are split and indexed at the page or chunk level, enabling precise retrieval of relevant sections.
- **Vectorless RAG**: Instead of using vector databases for semantic search, retrieval is performed using keyword, metadata, or sparse retrieval methods, reducing infrastructure complexity and cost.

## 3. How It Will Be Achieved

- Ingest and index documents at the page/chunk level with metadata.
- Use keyword or metadata-based retrieval to fetch relevant context for a given query or agent task.
- Dynamically construct prompts for LLMs using only the most relevant context, fitting within token limits.
- Optionally, apply summarization or deduplication to further optimize context.


## 4. Benefits Over Traditional RAG

- **Lower infrastructure cost** (no vector DB required)
- **Faster retrieval** for certain use cases
- **Greater transparency and control** over what context is selected
- **Easier to debug and audit** context selection
- **Better for structured or metadata-rich data**

### Additional Benefits for Financial Document-Based Questions/Prompts

- **Improved compliance and auditability:** Enables precise tracking of which financial documents and sections were used for each answer, supporting regulatory and audit requirements.
- **Reduced risk of hallucination:** By surfacing only the most relevant, contextually-matched financial data, the system minimizes the chance of generating unsupported or fabricated responses.
- **Fine-grained access control:** Allows retrieval and exposure of only permitted financial data, supporting privacy and confidentiality policies.
- **Enhanced explainability:** Makes it easier to trace answers back to specific financial statements, tables, or disclosures, which is critical for financial analysis and reporting.
- **Efficient handling of large, structured reports:** Optimized for extracting relevant context from lengthy, multi-section financial documents (e.g., annual reports, earnings releases) without exceeding LLM token limits.

## 5. Architecture Diagram

```
 +-------------------+      +-------------------+      +-------------------+
 |   Document Store  | ---> |   Page Indexer    | ---> |   Metadata Store  |
 +-------------------+      +-------------------+      +-------------------+
                                               |
                                               v
 +-------------------+      +-------------------+      +-------------------+
 |   Retrieval API   | <--- |   Context Builder | <--- |   Agent Platform  |
 +-------------------+      +-------------------+      +-------------------+
                                               |
                                               v
                                     +-------------------+
                                     |      LLM API      |
                                     +-------------------+
```

## 5a. AWS-Based Architecture Diagram

Below is a mapping of each component to suitable AWS services:


```mermaid
flowchart TD
    S3[S3 Document Store] --> Lambda1[Lambda / Glue Page Indexer]
    Lambda1 --> DynamoDB[DynamoDB / OpenSearch Metadata Store]
    Lambda1 --> APIGateway[API Gateway + Lambda Retrieval API]
    ECS[ECS/EKS/Lambda Agent Platform] --> Lambda2[Lambda Context Builder]
    Lambda2 --> APIGateway
    Lambda2 --> Bedrock[Bedrock / SageMaker / OpenAI API]
```

**Component to AWS Service Mapping:**

- **Document Store:** Amazon S3 (object storage for raw documents)
- **Page Indexer:** AWS Lambda (serverless processing) or AWS Glue (ETL for large-scale indexing)
- **Metadata Store:** Amazon DynamoDB (NoSQL) or Amazon OpenSearch (searchable metadata)
- **Retrieval API:** Amazon API Gateway + AWS Lambda (RESTful API)
- **Context Builder:** AWS Lambda (stateless context assembly)
- **Agent Platform:** AWS ECS/EKS (containerized agents) or Lambda (serverless agents)
- **LLM API:** Amazon Bedrock (managed LLMs), SageMaker (custom models), or external OpenAI API

This architecture leverages AWS managed services for scalability, reliability, and cost efficiency.

## 5b. AWS Call Flow Diagram

Below is a call flow diagram showing how each AWS component integrates in the platform:

### Call Flow Diagram


<p>
    <img src="img/mermaid-diagram-2026-03-24-212203.png" width="1400" height="600" />
</p>

## 6. High-Level Function Calls (Internal Platform)

### 1. `ingest_document(document, metadata)`
    - **Purpose:** Accepts a new document (text, PDF, etc.) and associated metadata (title, author, tags, etc.).
    - **Usage:** Used by internal tools or agents to add new knowledge to the platform.
    - **What it does:** Stores the document in the document store and records its metadata for later retrieval and filtering.


### 2. `index_pages(document_id)`
    - **Purpose:** Splits the ingested document into pages or logical chunks and indexes them.
    - **Usage:** Triggered after document ingestion or when updating existing documents.
    - **What it does:** Processes the document, creates page-level entries, and updates the metadata store for efficient retrieval.

#### 2a. Detailed Process: Index Pages for Page Index Format

Indexing pages is a critical step in enabling precise and efficient retrieval of relevant context for LLM workflows. The process for creating a page index format typically involves the following steps:

**Step 1: Document Chunking**
- Split the ingested document into logical pages or chunks. This can be based on physical page breaks (PDFs), section headers, or a fixed number of tokens/words.
- Tools: PDF parsers (e.g., PyPDF2, pdfplumber), text splitters (e.g., NLTK, spaCy, custom scripts).

**Step 2: Metadata Extraction**
- Extract metadata for each page/chunk, such as page number, section title, document ID, date, author, and any custom tags.
- Tools: Custom extraction scripts, regular expressions, document processing libraries.

**Step 3: Page Index Record Creation**
- For each chunk, create a structured record containing:
    - Document ID
    - Page/chunk number
    - Extracted text/content
    - Associated metadata
- Tools: Data serialization libraries (e.g., JSON, CSV, Parquet), pandas for tabular data.

**Step 4: Index Storage**
- Store the page index records in a searchable store (e.g., DynamoDB, OpenSearch, or a relational database).
- Tools: AWS SDKs (boto3), database connectors, OpenSearch clients.

**Step 5: Index Validation & Quality Checks**
- Validate that all pages are indexed, metadata is correct, and no content is missing or duplicated.
- Tools: Automated scripts, data validation libraries, manual spot checks.

**Step 6: (Optional) Enrichment & Preprocessing**
- Optionally, preprocess or enrich the indexed pages (e.g., keyword extraction, summarization, language detection).
- Tools: NLP libraries (spaCy, NLTK, transformers), custom enrichment scripts.


This structured page index enables fast, targeted retrieval for downstream LLM tasks, especially in scenarios where context window size is limited or precise provenance is required.

#### 2b. Node Summarization for Better Context Selection

Summarizing each node (page/chunk) is not strictly required, but it can greatly enhance retrieval quality and efficiency, especially for large or complex documents. Summaries provide concise overviews, help filter irrelevant content, and reduce the amount of text sent to the LLM.

**Benefits of Node Summarization:**
- Enables quick preview and ranking of nodes for relevance.
- Reduces risk of exceeding LLM token limits.
- Improves explainability and transparency of context selection.
- Especially useful for financial, legal, or technical documents.

**How to Summarize Each Node:**
1. After splitting and indexing, pass each chunk through an automated summarization model.
2. Store the summary alongside the original content and metadata in your index.

**Example: Using Hugging Face Transformers for Summarization**

```python
from transformers import pipeline

# Load a pre-trained summarization pipeline
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize_chunk(chunk_text):
    summary = summarizer(chunk_text, max_length=60, min_length=20, do_sample=False)[0]['summary_text']
    return summary

# Example usage:
chunk_text = """
The company reported a significant increase in revenue for the fiscal year, driven by strong sales in the technology sector. Operating expenses remained stable, and net profit margins improved compared to the previous year. The board announced a dividend for shareholders and outlined plans for future expansion.
"""
summary = summarize_chunk(chunk_text)
print("Summary:", summary)
```

**Integration Tips:**
- Add a `summary` field to your page index record.
- Use the summary for fast filtering, ranking, or as part of the context sent to the LLM.

### 3. `retrieve_context(query, metadata_filters)`
    - **Purpose:** Finds and returns the most relevant pages/chunks for a given query, optionally filtered by metadata (e.g., date, topic).
    - **Usage:** Called by agents or applications when they need context for a specific task or LLM call.
    - **What it does:** Searches the indexed pages using keyword, metadata, or sparse retrieval methods, returning a set of context chunks.

### 4. `build_prompt(context, task)`
    - **Purpose:** Constructs an optimized prompt for the LLM using the retrieved context and the agent’s task description.
    - **Usage:** Used internally before making an LLM call to ensure only the most relevant and concise information is included.
    - **What it does:** Formats the context and task into a prompt that fits within token limits, possibly applying summarization or deduplication.

### 5. `call_llm(prompt)`
    - **Purpose:** Sends the constructed prompt to the LLM and retrieves the response.
    - **Usage:** Used by the platform as the final step before returning results to the agent or user.
    - **What it does:** Interfaces with the LLM API (OpenAI, local model, etc.), handles errors, and returns the model’s output.

### 6. `log_usage(agent_id, tokens_used, context_ids)`
    - **Purpose:** Tracks which agent made the call, how many tokens were used, and which context chunks were involved.
    - **Usage:** For monitoring, analytics, and cost control within the company.
    - **What it does:** Records usage data in a log or database for later analysis, billing, or optimization.

This document provides a clear overview and can be expanded with more technical details as needed.
- `call_llm(prompt)`
- `log_usage(agent_id, tokens_used, context_ids)`

This document provides a clear overview and can be expanded with more technical details as needed.
