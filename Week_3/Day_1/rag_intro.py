
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API key kaha hai bhai")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"


# Step 1: Knowledge Base
knowledge_base = {
    "who is pari?": "Pari is a software engineer at XYZ company.",
    "age of pari?": "Pari is 20 years old.",
    "where does pari live?": "Pari lives in Greater Noida, UP."
}


# Step 2: Retrieve answer from Knowledge Base
def retrieve_answer(question):
    question = question.lower().strip()

    if "age of pari" in question:
        return knowledge_base["age of pari?"]

    elif "where does pari live" in question:
        return knowledge_base["where does pari live?"]

    elif "who is pari" in question:
        return knowledge_base["who is pari?"]

    else:
        return None


# Step 3: Ask LLM
def ask_llm(question):
    context = retrieve_answer(question)

    sys_prompt = f"""
Answer in one line only.
Answer the question based on the context provided.
If the context is not sufficient to answer the question,
say 'I don't know'.
Do not hallucinate.

Context: {context}
"""

    system_message = {
        "role": "system",
        "content": sys_prompt
    }

    message = {
        "role": "user",
        "content": question
    }

    messages = [system_message, message]

    response = client.chat.completions.create(
        model=model,
        messages=messages
    )

    answer = response.choices[0].message.content

    return answer


# Test
question = "What is pari's salary?"

print(ask_llm(question))
