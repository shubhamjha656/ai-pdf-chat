from typing import TypedDict, List, Annotated
import operator
from models.schemas import ChatMessage

class AgentState(TypedDict):
    messages: List[ChatMessage]
    question: str
    documents: List[dict]
    answer: str
