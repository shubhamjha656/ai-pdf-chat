from langgraph.graph import StateGraph, END
from agent.state import AgentState
from agent.nodes import retrieve_node, generate_node

def run_chat_agent(question: str, history: list):
    workflow = StateGraph(AgentState)
    
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("generate", generate_node)
    
    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", END)
    
    app = workflow.compile()
    
    inputs = {"question": question, "messages": history, "documents": [], "answer": ""}
    
    result = app.invoke(inputs)
    
    sources = [
        {"content": doc["content"], "metadata": doc["metadata"]}
        for doc in result.get("documents", [])
    ]
    
    return {
        "answer": result.get("answer", ""),
        "sources": sources
    }
