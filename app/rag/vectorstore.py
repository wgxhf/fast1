from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
from app.core.config import settings

def build_vectorstore(docs):
    embeddings = OpenAIEmbeddings(
        api_key=settings.OPENAI_API_KEY,
        base_url=settings.BASE_URL
    )
    return FAISS.from_documents(docs, embeddings)