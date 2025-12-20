# GenAI Shop Risk Assessment Application

A full-stack End-to-End GenAI application designed to verify shop details against image evidence. The system uses a multi-agent architecture powered by **LangGraph** and **Google Gemini** to analyze shop images and compare them against merchant-provided claims.

## 🏗 Architecture

The application consists of two main services:

1.  **Backend (FastAPI)**:
    *   **Orchestration**: Uses **LangGraph** to manage the workflow between agents.
    *   **Agents**:
        *   **Image Risk Assessment Agent**: Analyzes the uploaded image using Google's Gemini Multimodal model to extract details like store type, mobility, revenue band, and category.
        *   **Reviewing Agent**: Compares the extracted details with the user's JSON input. It flags discrepancies (e.g., user claims "fixed" structure, but image shows a "movable" cart).
    *   **Storage**: Stateless architecture (ready for VectorDB integration like Chroma/Faiss if needed for policy RAG).
    *   **Dependency Management**: Managed via `uv`.

2.  **Frontend (Streamlit)**:
    *   User-friendly interface for uploading images and pasting JSON payloads.
    *   Visualizes the risk assessment result ("Review Required" vs. "Not Required") and the reasoning.

## 🚀 Quick Start

### Prerequisites
*   **Docker** and **Docker Compose** installed.
*   A **Google Gemini API Key**.

### Running with Docker (Recommended)

1.  **Set your API Key**:
    You can export the key or pass it inline.
    ```bash
    export GOOGLE_API_KEY="your_actual_api_key_here"
    ```

2.  **Build and Run**:
    Use the provided `Makefile` for convenience.
    ```bash
    make docker-build
    make docker-run
    ```
    *Or using docker-compose directly:*
    ```bash
    docker-compose build
    docker-compose up
    ```

3.  **Access the App**:
    *   Frontend: [http://localhost:8501](http://localhost:8501)
    *   Backend Docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## 🛠 Local Development Setup

If you prefer to run the services locally without Docker.

### Prerequisites
*   **Python 3.12+**
*   **uv** (Python package manager): [Installation Guide](https://github.com/astral-sh/uv)

### Installation

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    make install
    # or
    uv sync
    ```

### Running the Backend

1.  Set the API key:
    ```bash
    export GOOGLE_API_KEY="your_key"
    ```
2.  Start the server:
    ```bash
    make run-backend
    ```
    The server will start at `http://0.0.0.0:8000`.

### Running the Frontend

In a new terminal:
1.  Start Streamlit:
    ```bash
    make run-frontend
    ```
    The UI will be available at `http://localhost:8501`.

## ⚙️ Configuration

| Variable | Service | Description | Default |
| :--- | :--- | :--- | :--- |
| `GOOGLE_API_KEY` | Backend | **Required**. API key for Google Gemini models. | *None* (Mocks data if missing) |
| `BACKEND_URL` | Frontend | URL of the backend API endpoint. | `http://localhost:8000/assess` |

## 📡 API Reference

### `POST /assess`

Endpoint to assess shop risk.

**Request:**
*   `Multipart/form-data`:
    *   `file`: The image file (jpg, png, webp).
    *   `data`: JSON string containing shop details.

**JSON Payload Structure (`data`):**
```json
{
    "store_name": "Joe's Electronics",
    "Address": "123 Main St",
    "merchant_category": "electronics",
    "store_mobility": "fixed", // "fixed" or "movable"
    "store_type": "brick_walled",
    "revenue_band": "medium"   // "low", "medium", "large"
}
```

**Response:**
```json
{
    "review_required": true,
    "reason": "Mobility mismatch: User claimed 'fixed', Image shows 'movable'",
    "extracted_details": { ... }
}
```

## 📂 Project Structure

```
.
├── backend/
│   ├── main.py          # FastAPI entry point
│   ├── graph.py         # LangGraph workflow & Agents
│   ├── schemas.py       # Pydantic models
│   └── Dockerfile       # Backend container config
├── frontend/
│   ├── app.py           # Streamlit application
│   └── Dockerfile       # Frontend container config
├── docker-compose.yml   # Orchestration
├── Makefile             # Command shortcuts
├── pyproject.toml       # Python dependencies (uv)
└── README.md            # Documentation
```
