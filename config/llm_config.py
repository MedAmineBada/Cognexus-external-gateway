from llama_index.llms.google_genai import GoogleGenAI

from config.env_config import env

llm = GoogleGenAI(api_key = env.GEMINI_API_KEY, model="gemini-3-flash-preview")

