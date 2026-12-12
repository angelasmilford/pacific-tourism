import os

from openai import OpenAI


def generate_answer(question, chunks):
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    model = os.getenv(
        "OPENAI_CHAT_MODEL",
        "gpt-6.3-astra",
    )

    source_text = []

    for index, chunk in enumerate(chunks, start=1):
        source_url = (
            chunk.document.source_url
            or chunk.document.source.url
        )

        source_text.append(
            f"[{index}] {chunk.document.title}\n"
            f"Publisher: {chunk.document.source.publisher}\n"
            f"URL: {source_url}\n"
            f"Excerpt: {chunk.content}"
        )

    prompt = f"""
You are the Pacific Compass tourism assistant.

Answer the question using only the provided source excerpts.
Do not invent facts. If the sources do not contain enough information,
say that the available sources do not provide a reliable answer.

Cite supporting sources using [1], [2], and so on.

Question:
{question}

Source excerpts:
{"\n\n".join(source_text)}
"""

    client = OpenAI(api_key=api_key)

    response = client.responses.create(
        model=model,
        input=prompt,
    )

    return response.output_text.strip()