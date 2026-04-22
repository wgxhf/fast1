from app.rag.chain import rag_with_memory

def ask(question: str, session_id: str):
    return rag_with_memory.invoke(
        {"question": question},
        config={"configurable": {"session_id": session_id}}
    )


def stream(question: str, session_id: str):
    return rag_with_memory.stream(
        {"question": question},
        config={"configurable": {"session_id": session_id}}
    )