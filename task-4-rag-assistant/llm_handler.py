import json
import os
import urllib.request

from dotenv import load_dotenv

load_dotenv()


def generate_grounded_answer(question, retrieved_chunks):
    context = "\n\n".join(
        f"[{item['source']}] {item['text']}" for item in retrieved_chunks
    )
    if not context.strip():
        return "Sufficient information is not available in the knowledge base."

    api_key = os.getenv("LLM_API_KEY")
    api_url = os.getenv(
        "LLM_API_URL",
        "https://api.openai.com/v1/chat/completions",
    )
    model = os.getenv("LLM_MODEL", "gpt-4o-mini")
    if not api_key:
        sentences = [
            item["text"]
            for item in retrieved_chunks
            if item["text"].strip()
        ]
        return " ".join(sentences[:2])

    payload = {
        "model": model,
        "temperature": 0,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an industrial maintenance assistant. Answer only "
                    "from the provided context. If the context does not contain "
                    "the answer, say that sufficient information is not available "
                    "in the knowledge base."
                ),
            },
            {
                "role": "user",
                "content": f"Context:\n{context}\n\nQuestion:\n{question}",
            },
        ],
    }
    request = urllib.request.Request(
        api_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["choices"][0]["message"]["content"].strip()
