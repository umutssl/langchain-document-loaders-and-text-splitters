# LangChain Document Loaders & Text Splitter Comparison

This project is designed to **demonstrate and compare Document Loaders and Text Splitter strategies** within the **LangChain** ecosystem through practical, hands-on examples. It primarily targets use cases such as **RAG (Retrieval Augmented Generation)**, **LLM-powered search**, and **document preprocessing pipelines**.

---

## 🎯 Project Purpose

* Showcase document loading from **different data sources** (Web, PDF, Excel)
* Compare **Character**, **Recursive**, and **Semantic** text splitting approaches
* Observe the impact of `chunk_size` and `chunk_overlap` parameters
* Provide an **interactive Streamlit interface** for side-by-side comparison

---

## 📁 Project Structure

```
.
├── loaders.py      # Examples of different LangChain document loaders
├── spliter.py      # Streamlit app for text splitter comparison
├── .env            # API keys (must NOT be committed)
└── README.md
```

---

## 📦 Technologies Used

* **Python 3.10+**
* **LangChain**
* **Streamlit**
* **OpenAI Embeddings**
* **Google Gemini (ChatGoogleGenerativeAI)**
* **Unstructured**
* **python-dotenv**

---

## 🔐 API Keys & Environment Variables

This project requires external API keys for OpenAI and Google Gemini.

For security reasons, **API keys are not included in this repository**. They are expected to be provided via environment variables.

### Local Setup

Create a `.env` file in the project root (this file is intentionally ignored and should not exist in the repository):

```env
openai=YOUR_OPENAI_API_KEY
googleai=YOUR_GOOGLE_GEMINI_API_KEY
```

> ⚠️ The `.env` file is intentionally **deleted / ignored** and must never be committed to GitHub.
> This follows standard security best practices.

---

## 📄 loaders.py — Document Loader Examples

This file contains practical examples of commonly used **LangChain document loaders**.

### 🌐 WebBaseLoader

* Fetches and parses content from a given URL
* Saves extracted text into a `.txt` file

### 📑 PyPDFLoader

* Loads PDF documents page by page
* Supports image extraction using `extract_images=True`

### 📊 UnstructuredExcelLoader

* Reads Excel files using the `unstructured` library
* Exports content as HTML via `text_as_html`

These examples provide a solid foundation for **preparing heterogeneous data sources** for LLM pipelines.

---

## ✂️ spliter.py — Text Splitter Comparison App

This file implements an **interactive Streamlit application** for comparing text splitters.

### Supported Splitter Types

1. **CharacterTextSplitter**

   * Splits text based on fixed character length
   * Simple and fast, but may break semantic coherence

2. **RecursiveCharacterTextSplitter**

   * Uses a hierarchical approach (paragraph → sentence → word)
   * Produces more balanced and context-aware chunks

3. **SemanticChunker**

   * Embedding-based semantic splitting
   * Produces the highest-quality chunks for RAG systems

### Application Features

* Live content processing from a target URL
* Adjustable `chunk_size` and `chunk_overlap`
* Side-by-side visualization of splitter outputs

---

## ▶️ How to Run

Install required dependencies:

```bash
pip install -r requirements.txt
```

Start the Streamlit application:

```bash
streamlit run spliter.py
```

---

## 🧠 Who Is This For?

* Developers learning **LangChain**
* Engineers building **RAG architectures**
* LLM practitioners working with document pipelines
* Anyone who wants to **visually understand text splitting strategies**

---

## 🚀 Future Improvements

* Vector database integration (FAISS, Chroma, Pinecone)
* Token-based splitter analysis
* UI support for PDF and Excel uploads
* Automatic summarization and embedding visualization

---

## 📌 Notes

This project is intended for **educational and demonstration purposes**, but it is structured to serve as a strong foundation for real-world RAG and LLM-based applications.

---

⭐ If you find this project useful, don’t forget to star the repository!
