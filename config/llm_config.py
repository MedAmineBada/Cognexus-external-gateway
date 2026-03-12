"""
This module configures the language model for the application.
"""
from llama_index.llms.google_genai import GoogleGenAI

from config import env

#An instance of the GoogleGenAI language model, configured with the API key and model name.
llm = GoogleGenAI(api_key = env.GEMINI_API_KEY, model=env.GEMINI_MODEL)