# BITS Risk Assistant (GenAI Shop Risk Assessment)

A multi-agent system powered by **LangGraph** and **Google Gemini** that automates shop risk assessment by verifying user-provided details against visual evidence from shop images.

## 🚀 Features

-   **Image Analysis**: Uses Google Gemini (Multimodal LLM) to extract shop details such as store name, merchant category, store type, mobility, and revenue band from an uploaded image.
-   **Risk Assessment**: A "Review Agent" compares the user's claimed details with the AI-extracted details.
-   **Automated Verification**: Automatically flags discrepancies (e.g., user claims "fixed" mobility but image shows a "movable" cart).
-   **Interactive UI**: A user-friendly Streamlit interface for uploading images and inputting data.
-   **REST API**: A FastAPI backend exposing the assessment logic for integration.

## 🛠️ Tech Stack

-   **Backend**: Python, FastAPI
-   **Frontend**: Streamlit
-   **AI/Orchestration**: LangChain, LangGraph, Google Gemini (via `langchain-google-genai`)
-   **Infrastructure**: Docker, Docker Compose
-   **Package Management**: `uv`

## 📋 Prerequisites

-   **Python 3.12+**
-   **Docker** & **Docker Compose** (optional, for containerized run)
-   **Google API Key** (Required for Gemini models)

## ⚡ Quick Start

### Option 1: Using Docker (Recommended)

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Set your Google API Key:**
    You need to pass the `GOOGLE_API_KEY` to the container. You can do this by exporting it in your shell before running docker-compose, or creating a `.env` file (though `docker-compose.yml` in this repo might need adjustment to read it).

    The easiest way with the current setup is to export it:
    ```bash
    export GOOGLE_API_KEY="your_google_api_key_here"
    ```

3.  **Build and Run:**
    ```bash
    make docker-build
    make docker-run
    ```
    Or manually:
    ```bash
    docker-compose up --build
    ```

4.  **Access the Application:**
    -   **Frontend (UI):** [http://localhost:8501](http://localhost:8501)
    -   **Backend (API):** [http://localhost:8000/docs](http://localhost:8000/docs)

### Option 2: Local Development

1.  **Install `uv` (if not installed):**
    ```bash
    pip install uv
    ```

2.  **Install Dependencies:**
    ```bash
    make install
    ```

3.  **Set Environment Variables:**
    ```bash
    export GOOGLE_API_KEY="your_google_api_key_here"
    ```

4.  **Run the Backend:**
    ```bash
    make run-backend
    ```
    The API will be available at [http://localhost:8000](http://localhost:8000).

5.  **Run the Frontend (in a new terminal):**
    ```bash
    make run-frontend
    ```
    The UI will open at [http://localhost:8501](http://localhost:8501).

## 📂 Project Structure

```
├── backend/                # Backend logic
│   ├── graph.py            # LangGraph workflow (Agents & Nodes)
│   ├── main.py             # FastAPI entry point
│   ├── schemas.py          # Pydantic data models
│   └── Dockerfile          # Backend container definition
├── frontend/               # Frontend logic
│   ├── app.py              # Streamlit application
│   └── Dockerfile          # Frontend container definition
├── Makefile                # Shortcut commands
├── docker-compose.yml      # Orchestration for Backend + Frontend
├── pyproject.toml          # Dependencies (managed by uv)
├── uv.lock                 # Lock file
└── README.md               # Documentation
```

## 🔌 API Documentation

### POST `/assess`

Evaluates a shop's risk profile.

-   **Input:**
    -   `file`: Image file (multipart/form-data)
    -   `data`: JSON string matching `ShopDetails` schema.

-   **`ShopDetails` Schema:**
    ```json
    {
      "store_name": "string",
      "Address": "string",
      "merchant_category": "string",
      "store_mobility": "fixed" | "movable",
      "store_type": "string",
      "revenue_band": "low" | "medium" | "large"
    }
    ```

-   **Output (`ReviewResult`):**
    ```json
    {
      "review_required": boolean,
      "reason": "string",
      "extracted_details": { ... }
    }
    ```

## 🎮 Usage Guide

1.  Open the Streamlit UI.
2.  **Upload** a clear image of a shop storefront.
3.  **Edit the JSON** in the text area to match the shop's claimed details (or test with mismatches to see the review logic in action).
4.  Click **"Assess Risk"**.
5.  View the result:
    -   **Green Check**: Details match, no review needed.
    -   **Red Warning**: Discrepancies found, manual review required (reasons provided).
