from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
    api_key="ollama",  # required by the SDK, ignored by Ollama
)

def clean(text: str) -> str:
    """Strip the ```json fences local models add despite instructions."""
    return text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()