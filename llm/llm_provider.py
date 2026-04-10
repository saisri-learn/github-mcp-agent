from langchain.chat_models import ChatOpenAI
from config.settings import settings


def get_llm():
    return ChatOpenAI(
        model=settings.MODEL_NAME,
        temperature=0
    )