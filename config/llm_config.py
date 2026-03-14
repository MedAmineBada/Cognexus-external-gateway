"""
This module configures the language model for the application.
"""
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.llms.groq import Groq
from config import env

#An instance of the GoogleGenAI language model, configured with the API key and model name.
# Primary LLM: Gemini
llm_gemini = GoogleGenAI(
    api_key=env.GEMINI_API_KEY,
    model=env.GEMINI_MODEL
)

# Fallback LLM: Groq
llm_groq = Groq(
    model=env.GROQ_MODEL,
    api_key=env.GROQ_API_KEY
)