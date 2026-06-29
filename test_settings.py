from src.config.settings import (
    GROQ_API_KEY,
    DEFAULT_MODEL,
    DEFAULT_TEMPERATURE,
)

print("API Key Loaded:", GROQ_API_KEY is not None)
print("Model:", DEFAULT_MODEL)
print("Temperature:", DEFAULT_TEMPERATURE)