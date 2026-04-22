from langchain_community.document_loaders import TextLoader, PyPDFLoader, WebBaseLoader

def load_docs():
    docs = []

    docs.extend(TextLoader("test.txt").load())

    # 可选（有就放）
    # docs.extend(PyPDFLoader("test.pdf").load())
    # docs.extend(WebBaseLoader("https://example.com").load())

    return docs