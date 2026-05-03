from langchain_groq import ChatGroq
from core.config import settings

llm = ChatGroq(model = settings.LLM_MODEL, 
               temperature = 0, 
               max_tokens = 1500, 
               api_key = settings.GROQ_API_KEY, max_retries=1)
