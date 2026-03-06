from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.agents.base_agent import BaseAgent, AgentState
from app.config import settings

class UserResearchAgent(BaseAgent):
    """Agent for conducting user research and persona development"""
    
    def __init__(self, llm=None):
        super().__init__(llm or ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.7))
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert user researcher. Create detailed user personas and research insights."),
            ("human", """Based on the following project, conduct user research:

Project Title: {title}
Project Description: {description}

Generate comprehensive user research including:
1. Target User Personas (3-5 personas)
2. User Pain Points
3. User Goals and Motivations
4. User Journey Map
5. Key User Scenarios

Format the output in markdown.""")
        ])
        self.chain = self.prompt | self.llm
    
    async def process(self, state: AgentState) -> dict:
        response = await self.chain.ainvoke({
            "title": state["project_title"],
            "description": state["project_description"]
        })
        
        return {
            "user_research": response.content,
            **self.log_progress("用户研究完成", 50)
        }
