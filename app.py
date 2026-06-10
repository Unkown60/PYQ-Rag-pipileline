"""
RAG Exam Assistant — Flask API
Serves the AI-powered exam assistant backend.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests as http_requests
from data import data

# ─── Config ───────────────────────────────────────────────────
OLLAMA_MODEL = "llama3"   # Switch easily: "llama3", "mistral", "phi"

# ─── App Setup ────────────────────────────────────────────────
app = Flask(__name__)
CORS(app)

# ─── Model & Index (loaded once at startup) ───────────────────
print("⏳ Loading embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

print("⏳ Creating FAISS index (cosine similarity)...")
questions = [item["question"] for item in data]
embeddings = model.encode(questions)

# Normalize embeddings for cosine similarity via Inner Product
embeddings = np.array(embeddings, dtype='float32')
faiss.normalize_L2(embeddings)

dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)  # Inner Product on normalized = cosine similarity
index.add(embeddings)

print(f"✅ Index ready — {len(questions)} questions loaded.\n")


# ─── Helper: Deduplicate Matches ──────────────────────────────
def get_unique_matches(indices, scores, max_results=5):
    """Filter duplicate questions and return top unique matches sorted by score (descending)."""
    seen = set()
    unique = []
    for idx, score in zip(indices, scores):
        idx = int(idx)
        q_text = data[idx]["question"].strip().lower()
        if q_text not in seen:
            seen.add(q_text)
            unique.append((idx, float(score)))
        if len(unique) >= max_results:
            break
    # Sort by cosine similarity descending (higher = better)
    unique.sort(key=lambda x: x[1], reverse=True)
    return unique


# ─── Helper: Call Ollama ──────────────────────────────────────
def ask_llm(prompt):
    """Send a prompt to the local Ollama instance and return the response."""
    try:
        response = http_requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        response.raise_for_status()
        return response.json()["response"]
    except http_requests.exceptions.ConnectionError:
        return "⚠️ Could not connect to Ollama. Make sure it's running on port 11434."
    except http_requests.exceptions.Timeout:
        return "⚠️ Ollama took too long to respond. Try a simpler question."
    except Exception as e:
        return f"⚠️ Error from Ollama: {str(e)}"


# ─── API Endpoint ─────────────────────────────────────────────
@app.route("/ask", methods=["POST"])
def ask():
    """
    Accepts: { "query": "your question here" }
    Returns: { "answer": "...", "matches": [...], "status": "standard|similar|new" }
    """
    body = request.get_json(silent=True)

    if not body or "query" not in body:
        return jsonify({"error": "Missing 'query' field in request body."}), 400

    query = body["query"].strip()
    if not query:
        return jsonify({"error": "Query cannot be empty."}), 400

    # Encode + normalize query for cosine similarity
    query_vec = model.encode([query])
    query_vec = np.array(query_vec, dtype='float32')
    faiss.normalize_L2(query_vec)

    # Search FAISS — retrieve 7 candidates, deduplicate to top 5
    D, I = index.search(query_vec, k=7)
    scores = D[0]
    top_indices = I[0]

    # Deduplicate and keep best 5
    unique_matches = get_unique_matches(top_indices, scores, max_results=5)

    # Classify using cosine similarity (higher = more similar)
    top_score = unique_matches[0][1] if unique_matches else 0.0
    if top_score > 0.85:
        status = "standard"
    elif top_score > 0.65:
        status = "similar"
    else:
        status = "new"

    # Build structured context from unique matches
    context = ""
    matches = []
    for rank, (idx, score) in enumerate(unique_matches):
        item = data[idx]
        q = item["question"]
        a = item["answer"]

        context += f"--- Reference {rank+1} (Relevance: {score:.2f}) ---\n"
        context += f"Question: {q}\n"
        context += f"Answer: {a}\n"
        context += f"Topic: {item.get('topic', 'N/A')}\n"
        context += f"Difficulty: {item.get('difficulty', 'N/A')}\n"
        context += f"Marks: {item.get('marks', 'N/A')}\n\n"

        matches.append({
            "question": q,
            "answer": a,
            "year": item.get("year", "N/A"),
            "marks": item.get("marks", "N/A"),
            "difficulty": item.get("difficulty", "N/A"),
            "topic": item.get("topic", "N/A"),
            "exam_type": item.get("exam_type", "N/A"),
            "module": item.get("module", "N/A"),
            "relevance": round(score * 100),
        })

    # Build prompt
    prompt = f"""You are an expert Computer Organization and Architecture professor.

Use ONLY the given context.

Context:
{context}

Student Question:
{query}

Instructions:
- Answer in exam format
- Use bullet points or steps
- Be precise and structured
- Avoid vague explanations
- Prefer concepts from context
- If context is weak, still answer using strong fundamentals"""

    # Call Ollama
    answer = ask_llm(prompt)

    return jsonify({
        "answer": answer,
        "matches": matches,
        "status": status
    })


# ─── Health Check ─────────────────────────────────────────────
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "questions_loaded": len(questions),
        "model": "all-MiniLM-L6-v2",
        "similarity": "cosine (IndexFlatIP)",
        "ollama_model": OLLAMA_MODEL
    })


# ─── Run ──────────────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True, port=5000)
