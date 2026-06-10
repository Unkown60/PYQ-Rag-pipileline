from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests
from data import data

# -------------------------------
# CONFIG: Switch Ollama model easily
# Options: "llama3", "mistral", "phi"
# -------------------------------
OLLAMA_MODEL = "llama3"

# -------------------------------
# STEP 1: Load embedding model
# -------------------------------
print("Loading embedding model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

# -------------------------------
# STEP 2: Create embeddings
# -------------------------------
print("Creating embeddings...")
questions = [item["question"] for item in data]
embeddings = model.encode(questions)

# -------------------------------
# STEP 3: FAISS index (COSINE similarity via normalized Inner Product)
# -------------------------------
embeddings = np.array(embeddings, dtype='float32')
faiss.normalize_L2(embeddings)  # Normalize for cosine similarity

dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)  # Inner Product = cosine on normalized vectors
index.add(embeddings)

print(f"Index ready — {len(questions)} questions loaded.\n")

# -------------------------------
# STEP 4: Ollama function
# -------------------------------
def ask_llm(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False
            }
        )
        return response.json()["response"]
    except Exception as e:
        return f"Error connecting to Ollama: {e}"

# -------------------------------
# STEP 5: Deduplicate matches
# Returns top-N unique questions sorted by similarity
# -------------------------------
def get_unique_matches(indices, scores, max_results=5):
    """Filter duplicate questions and return top unique matches sorted by score."""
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
    # Sort by score descending (higher = more similar for cosine)
    unique.sort(key=lambda x: x[1], reverse=True)
    return unique

# -------------------------------
# STEP 6: Query loop
# -------------------------------
while True:
    query = input("Enter your question (or type 'exit'): ")

    if query.lower() == "exit":
        break

    # Encode + normalize query for cosine similarity
    query_vec = model.encode([query])
    query_vec = np.array(query_vec, dtype='float32')
    faiss.normalize_L2(query_vec)

    # Search — retrieve 7 candidates, deduplicate to 5
    D, I = index.search(query_vec, k=7)
    scores = D[0]
    top_indices = I[0]

    # Deduplicate and keep top 5
    unique_matches = get_unique_matches(top_indices, scores, max_results=5)

    # Classify using cosine similarity (higher = more similar)
    top_score = unique_matches[0][1] if unique_matches else 0.0
    if top_score > 0.85:
        status = "standard"
    elif top_score > 0.65:
        status = "similar"
    else:
        status = "new"

    # -------------------------------
    # STEP 7: Build structured context
    # -------------------------------
    context = ""
    for rank, (idx, score) in enumerate(unique_matches):
        item = data[idx]
        context += f"--- Reference {rank+1} (Relevance: {score:.2f}) ---\n"
        context += f"Question: {item['question']}\n"
        context += f"Answer: {item['answer']}\n"
        context += f"Topic: {item.get('topic', 'N/A')}\n"
        context += f"Difficulty: {item.get('difficulty', 'N/A')}\n"
        context += f"Marks: {item.get('marks', 'N/A')}\n\n"

    # -------------------------------
    # STEP 8: Improved Prompt
    # -------------------------------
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

    # -------------------------------
    # STEP 9: Call Ollama
    # -------------------------------
    answer = ask_llm(prompt)

    # -------------------------------
    # STEP 10: Clean output
    # -------------------------------
    print("\n" + "=" * 50)
    print(f"📌 User Question: {query}")
    print(f"🏷️  Status: ", end="")

    if status == "standard":
        print("✅ Common exam question")
    elif status == "similar":
        print("🔁 Similar to previous questions")
    else:
        print("🆕 New type of question")

    print(f"\n📚 Top {len(unique_matches)} Unique Matches:")
    for rank, (idx, score) in enumerate(unique_matches):
        item = data[idx]
        print(f"  {rank+1}. [{score:.2f}] ({item.get('year','N/A')} | {item.get('marks','N/A')}M | {item.get('difficulty','N/A')}) {item['question'][:100]}...")

    print(f"\n🤖 AI Answer:\n")
    print(answer)
    print("=" * 50 + "\n")