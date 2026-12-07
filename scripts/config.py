import os
import sys

from dotenv import load_dotenv

from langchain.chat_models import init_chat_model

load_dotenv()

CHAT_MODEL = "openai:gpt-5.6-luna"
EMBED_MODEL = "text-embedding-3-small"
INDEX_NAME = "agriculture-test"

def chat_model(**kwargs):
    return init_chat_model(CHAT_MODEL, **kwargs)

def embeddings():
    from langchain_openai import OpenAIEmbeddings

    return OpenAIEmbeddings(model=EMBED_MODEL)

def rule(title: str = "") -> None:
    """Section heading, so a script reads like a lesson while it runs."""
    print("\n" + "=" * 78)
    if title:
        print(title)
        print("=" * 78)