"""
Application configuration settings.

This module is responsible for:
1. Loading environment variables.
2. Providing centralized access to configuration values.
"""

from dotenv import load_dotenv
import os

# Load variables from the .env file into the process environment.
load_dotenv()

# Read the Groq API key once and expose it as a constant.
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Default model used throughout the project.
DEFAULT_MODEL = "llama-3.3-70b-versatile"

# Default temperature for factual answers.
DEFAULT_TEMPERATURE = 0.0

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

VECTOR_DB_PATH = "vector_store"

COLLECTION_NAME = "phonepe_transactions"

RETRIEVER_K = 4
SEARCH_TYPE = "similarity"