from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from services.vector_store import get_retriever
from agent.state import AgentState

def retrieve_node(state: AgentState):
    question = state["question"]
    retriever = get_retriever()
    docs = retriever.invoke(question)
    
    formatted_docs = [
        {"content": doc.page_content, "metadata": doc.metadata}
        for doc in docs
    ]
    
    return {"documents": formatted_docs}

def generate_node(state: AgentState):
    question = state["question"]
    documents = state.get("documents", [])
    history = state.get("messages", [])
    
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
    
    # Format context
    context = "\n\n".join([f"Source ({doc['metadata'].get('source', 'Unknown')}): {doc['content']}" for doc in documents])
    
    # Format history
    history_str = ""
    if history:
        history_str = "\n".join([f"{msg.role}: {msg.content}" for msg in history])
        
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an AI assistant for a PDF document. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say that you don't know. Use three sentences maximum and keep the answer concise.\n\nContext: {context}"),
        ("human", "Chat History:\n{history}\n\nQuestion: {question}")
    ])
    
    chain = prompt | llm
    
    response = chain.invoke({
        "context": context,
        "history": history_str,
        "question": question
    })
    
    return {"answer": response.content}
