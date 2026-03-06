from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from app.agents.base_agent import AgentState
from app.agents.requirement_agent import RequirementAgent
from app.agents.user_research_agent import UserResearchAgent
from app.agents.competitor_agent import CompetitorAgent
from app.agents.prd_writer_agent import PRDWriterAgent
from app.config import settings

class OrchestratorAgent:
    """Orchestrator that coordinates the multi-agent PRD generation workflow"""
    
    def __init__(self):
        self.llm = ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.7)
        self.requirement_agent = RequirementAgent(self.llm)
        self.user_research_agent = UserResearchAgent(self.llm)
        self.competitor_agent = CompetitorAgent(self.llm)
        self.prd_writer_agent = PRDWriterAgent(self.llm)
        self.graph = self._build_graph()
    
    def _build_graph(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("requirement_analysis", self.requirement_agent.process)
        workflow.add_node("user_research", self.user_research_agent.process)
        workflow.add_node("competitor_analysis", self.competitor_agent.process)
        workflow.add_node("prd_writing", self.prd_writer_agent.process)
        
        # Set entry point
        workflow.set_entry_point("requirement_analysis")
        
        # Add edges - sequential workflow
        workflow.add_edge("requirement_analysis", "user_research")
        workflow.add_edge("user_research", "competitor_analysis")
        workflow.add_edge("competitor_analysis", "prd_writing")
        workflow.add_edge("prd_writing", END)
        
        return workflow.compile()
    
    async def generate_prd(self, title: str, description: str) -> dict:
        """Execute the PRD generation workflow"""
        initial_state: AgentState = {
            "messages": [],
            "project_title": title,
            "project_description": description,
            "requirements": "",
            "user_research": "",
            "competitor_analysis": "",
            "prd_draft": "",
            "current_step": "开始生成 PRD",
            "progress": 0
        }
        
        result = await self.graph.ainvoke(initial_state)
        return result
