

import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import (
    PointStruct,
    VectorParams,
    Distance
)
from sentence_transformers import SentenceTransformer
from groq import Groq

# Part 1: Load environment variables
load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not all([QDRANT_URL, QDRANT_API_KEY, GROQ_API_KEY]):
    raise ValueError(
        "Please check QDRANT_URL, QDRANT_API_KEY "
        "and GROQ_API_KEY in your .env file."
    )

# Part 2: Connect to Qdrant Cloud
client = QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY
)

print("Connected to Qdrant Cloud")

# Connect to Groq
groq_client = Groq(api_key=GROQ_API_KEY)

# Part 3: Create collection if it does not exist
COLLECTION_NAME = "knowledge"
EMBEDDING_SIZE = 384

if not client.collection_exists(COLLECTION_NAME):
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=EMBEDDING_SIZE,
            distance=Distance.COSINE
        )
    )
    print(f"Created collection: {COLLECTION_NAME}")
else:
    print(f"Using existing collection: {COLLECTION_NAME}")

# Part 4: Load knowledge
with open("knowledge.txt", "r", encoding="utf-8") as f:
    documents = [
        line.strip()
        for line in f
        if line.strip()
    ]

if not documents:
    raise ValueError("knowledge.txt contains no documents.")

print(f"Loaded {len(documents)} documents")

# Part 5: Generate embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(documents)

print(f"Generated {len(embeddings)} embeddings")
print(f"Embedding size: {len(embeddings[0])}")

# Part 6: Create Qdrant points
points = []

for i, embedding in enumerate(embeddings):
    point = PointStruct(
        id=i,
        vector=embedding.tolist(),
        payload={"text": documents[i]}
    )
    points.append(point)

# Part 7: Upload documents to Qdrant
client.upsert(
    collection_name=COLLECTION_NAME,
    points=points,
    wait=True
)

print(f"Uploaded {len(points)} points to Qdrant")

# Part 8: Search relevant documents
def search(query, top_k=3):
    query_vector = model.encode(query).tolist()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=top_k,
        with_payload=True
    ).points

    return results

# Part 9: Ask the LLM using retrieved context
def ask_llm(question, context):
    prompt = f"""
You are a helpful assistant.

Answer the question using only the context below.
If the answer is not present in the context,
say "I don't know".

Context:
{context}

Question:
{question}
"""

    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

# Part 10: Test the RAG pipeline
test_query = "What is the capital of France?"

search_results = search(test_query, top_k=3)

print(f"\nSearch results for: {test_query}")

for result in search_results:
    print(f"Score: {result.score}")
    print(f"Text: {result.payload['text']}\n")

context = "\n".join(
    result.payload["text"]
    for result in search_results
)

answer = ask_llm(test_query, context)

print("Answer from LLM:", answer)

