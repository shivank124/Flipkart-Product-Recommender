# Flipkart Product Recommender Chatbot

A conversational product recommendation chatbot built on Flipkart product data. It uses a RAG (Retrieval-Augmented Generation) pipeline — products are embedded and stored in a vector database, and user queries are answered by retrieving relevant products and generating natural language responses via an LLM.

---

## Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq (via `langchain-groq`) |
| Embeddings | HuggingFace (`langchain-huggingface`) |
| Vector Store | AstraDB (`langchain-astradb`) |
| Dataset | Flipkart products dataset via HuggingFace `datasets` |
| Web Framework | Flask |
| Observability | Prometheus (`prometheus_client`) |
| Containerization | Docker |
| Orchestration | Kubernetes (optional) |

---

## Project Structure

```
.
├── app.py                    # Flask app — routes and app factory
├── flipkart/
│   ├── data_ingestion.py     # Loads dataset, creates/loads vector store
│   └── rag_chain.py          # Builds the conversational RAG chain
├── templates/
│   └── index.html            # Chat UI
├── Dockerfile
├── flask-deployment.yaml     # Kubernetes Deployment + Service manifest
├── requirements.txt
└── setup.py
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- A [Groq API key](https://console.groq.com/)
- A [HuggingFace token](https://huggingface.co/settings/tokens)
- An [AstraDB](https://astra.datastax.com/) database with an application token

### 1. Clone the repository

```bash
git clone https://github.com/your-username/flipkart-product-recommender.git
cd flipkart-product-recommender
```

### 2. Set up environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY="your_groq_api_key"
HF_TOKEN="your_huggingface_token"
HUGGINGFACEHUB_API_TOKEN="your_huggingface_token"
ASTRA_DB_API_ENDPOINT="your_astra_db_endpoint"
ASTRA_DB_APPLICATION_TOKEN="your_astra_db_token"
ASTRA_DB_KEYSPACE="default_keyspace"
```

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

### 3. Install dependencies

```bash
pip install -e .
```

### 4. Run the app

```bash
python app.py
```

Visit `http://localhost:5000` in your browser.

---

## Docker

### Build the image

```bash
docker build -t flipkart-product-recommender .
```

### Run the container

```bash
docker run -p 5000:5000 --env-file .env flipkart-product-recommender
```

---

## Kubernetes Deployment (Optional)

First, create a Kubernetes secret from your `.env` file:

```bash
kubectl create secret generic llmops-secrets --from-env-file=.env
```

Then apply the deployment manifest:

```bash
kubectl apply -f flask-deployment.yaml
```

This creates a `Deployment` with 1 replica and exposes it via a `LoadBalancer` service on port 80.

---

## Observability

Prometheus metrics are exposed at `/metrics`. The app tracks:

- `http_request_total` — total incoming requests
- `http_response_total` — total responses served

You can scrape this endpoint with a Prometheus instance or view raw metrics directly in the browser.

---

## How It Works

1. **Data Ingestion** — `DataIngestion` loads the Flipkart products dataset and ingests it into AstraDB as vector embeddings using a HuggingFace embedding model. On subsequent runs, `load_existing=True` skips re-ingestion and loads the existing store.

2. **RAG Chain** — `RAGChainBuilder` creates a conversational retrieval chain using LangChain. User queries are matched against the vector store and the top results are passed as context to the Groq LLM, which generates a natural language recommendation.

3. **Flask App** — The `/` route serves the chat UI and `/get` handles user messages, invoking the RAG chain and returning the response.

---

## Author

**Shivank**  
AI Engineer  
[GitHub](https://github.com/your-username) · [LinkedIn](https://linkedin.com/in/your-profile)
