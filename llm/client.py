from config.settings import GEMINI_API_KEY, MODEL_NAME
from langchain_google_genai import ChatGoogleGenerativeAI

class LLMClient:
    def __init__(self):
        self.model = ChatGoogleGenerativeAI(model=MODEL_NAME, api_key=GEMINI_API_KEY)