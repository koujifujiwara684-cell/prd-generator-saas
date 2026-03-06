from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.agents.base_agent import BaseAgent, AgentState
from app.config import settings

class PRDWriterAgent(BaseAgent):
    """Agent for writing the final PRD document"""
    
    def __init__(self, llm=None):
        super().__init__(llm or ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.7))
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert technical writer. Create a comprehensive PRD document."),
            ("human", """Based on the following inputs, create a complete PRD document:

Project Title: {title}
Project Description: {description}

Requirements Analysis:
{requirements}

User Research:
{user_research}

Competitor Analysis:
{competitor_analysis}

Create a professional PRD document with the following structure:
1. Executive Summary
2. Product Vision
3. Goals and Objectives
4. User Personas
5. User Stories
6. Functional Requirements
7. Non-Functional Requirements
8. Technical Requirements
9. Success Metrics
10. Timeline and Milestones
11. Risks and Mitigation

Format the output in markdown with proper headers and sections.""")
        ])
        self.chain = self.prompt | self.llm
    
    async def process(self, state: AgentState) -> dict:
        response = await self.chain.ainvoke({
            "title": state["project_title"],
            "description": state["project_description"],
            "requirements": state["requirements"],
            "user_research": state["user_research"],
            "competitor_analysis": state["competitor_analysis"]
        })
        
        return {
            "prd_draft": response.content,
            **self.log_progress("PRD 撰写完成", 100)
        }
