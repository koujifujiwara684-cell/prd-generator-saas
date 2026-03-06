from abc import ABC, abstractmethod
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import operator

class AgentState(TypedDict):
    """State for LangGraph workflow"""
    messages: Annotated[Sequence[BaseMessage], operator.add]
    project_title: str
    project_description: str
    requirements: str
    user_research: str
    competitor_analysis: str
    prd_draft: str
    current_step: str
    progress: int

class BaseAgent(ABC):
    """Base class for all PRD agents"""
    
    def __init__(self, llm=None):
        self.llm = llm
        self.name = self.__class__.__name__
    
    @abstractmethod
    async def process(self, state: AgentState) -> AgentState:
        """Process the current state and return updated state"""
        pass
    
    def log_progress(self, step: str, progress: int) -> dict:
        """Log progress update"""
        return {
            "current_step": step,
            "progress": progress
        }
