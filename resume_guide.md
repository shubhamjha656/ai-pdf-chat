# AI PDF Chat - Resume & Interview Guide

This document contains everything you need to know about the project to put it on your resume and confidently talk about it in interviews. 

## 1. Resume Bullet Points

You can mix and match these bullets under a project titled **"Agentic AI PDF Chatbot"** or **"Enterprise RAG Application"**:

* **Architected an Agentic RAG Application:** Built a full-stack AI application allowing users to upload and converse with large PDF documents using **Python, FastAPI, and Next.js**.
* **Orchestrated Stateful AI Workflows:** Leveraged **LangGraph** to build a robust agentic state machine that manages conversation history, dynamically routes queries, and executes semantic retrieval.
* **Built Semantic Search Pipeline:** Developed a high-performance document ingestion pipeline utilizing **PyPDF** for extraction, **LangChain** for recursive text chunking, and **OpenAI Embeddings** stored locally in **ChromaDB**.
* **Implemented Anti-Hallucination Guardrails:** Designed constrained prompt templates (`ChatPromptTemplate`) that force the AI to cite specific source chunks and safely fallback when context is missing.
* **Engineered Modern Full-Stack UI:** Created a responsive, two-pane SaaS interface using **Next.js 15, React, and Tailwind CSS v4**, featuring real-time loading states and an interactive citation component that displays exact source metadata to the user.

---

## 2. Technical Architecture (How It Works)

If an interviewer asks, *"Walk me through the architecture,"* here is how the system is built:

### A. The Document Ingestion Pipeline (Upload Flow)
1. **Frontend:** The user uploads a PDF via the React sidebar. An `axios` multipart/form-data request is sent to the backend.
2. **Extraction:** The FastAPI backend receives the file and passes it to `pypdf`, which extracts raw text from every page.
3. **Chunking:** The raw text is passed into a `RecursiveCharacterTextSplitter` (chunk size: 1000, overlap: 200). This ensures paragraphs aren't cut off awkwardly, preserving semantic meaning.
4. **Embedding & Storage:** Each chunk is converted into a vector using OpenAI Embeddings and stored in **ChromaDB** alongside metadata (like the source filename and chunk ID).

### B. The Agentic Retrieval Pipeline (Chat Flow)
1. **State Initialization:** When a user asks a question, the query and the last 6 messages of chat history are sent to the backend.
2. **LangGraph State Machine:** The request enters the LangGraph workflow (`agent/workflow.py`), which manages an `AgentState` object containing the history, the question, and retrieved documents.
3. **Retrieval Node:** The graph first triggers the `retrieve_node`. This node queries ChromaDB using semantic search to find the top 4 most relevant text chunks.
4. **Generation Node:** The graph transitions to the `generate_node`. It injects the retrieved chunks and the chat history into a strictly formatted System Prompt. The OpenAI LLM (`gpt-3.5-turbo`) reads the prompt and generates a concise, accurate answer based *only* on the provided chunks.
5. **Response:** The graph ends, and FastAPI sends the generated answer—along with the exact source chunks and their metadata—back to the Next.js frontend, where it is beautifully rendered.

---

## 3. Tech Stack Breakdown

Be prepared to explain *why* you chose these tools:

* **FastAPI:** Chosen for its asynchronous capabilities (great for I/O bound LLM calls) and automatic Pydantic data validation.
* **Next.js & Tailwind CSS:** Chosen to provide a highly polished, production-ready, and responsive SaaS interface quickly.
* **LangGraph (over just LangChain):** Chosen because LangChain alone is just a chain of events, whereas LangGraph allows for *stateful, cyclic agent architectures* (making it easy to add future features like a "Grader Agent" that checks if the answer is good, and loops back if it isn't).
* **ChromaDB:** Chosen as a lightweight, open-source vector database that runs entirely locally, removing the need for a complex cloud database setup during prototyping.

> [!TIP]
> **Interview Question to Anticipate:** *"How would you scale this?"*
> **Your Answer:** *"Currently, ChromaDB runs locally in the file system. To scale, I would migrate the vector store to a managed solution like Pinecone or pgvector on PostgreSQL. I would also add Redis or PostgreSQL to persist conversation histories (LangGraph Checkpointing) rather than managing history strictly in the React state."*
