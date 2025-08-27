import os
from typing import Optional
import google.generativeai as genai


class GeminiClient:
    def __init__(self, model: str | None = None, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
        self.model_name = model or os.environ.get("GEMINI_MODEL", "gemini-1.5-flash")
        self.client = None

    def _ensure_client(self):
        # The google-generativeai API creates models on demand
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY not configured")
        return genai.GenerativeModel(self.model_name)

    def ask(self, prompt: str) -> str:
        model = self._ensure_client()
        resp = model.generate_content(prompt)
        return resp.text or "I'm sorry, I couldn't generate a response."
