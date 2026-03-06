from typing import TypedDict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.agents.base_agent import BaseAgent, AgentState
from app.config import settings

class RequirementAgent(BaseAgent):
    """Agent for analyzing and documenting requirements"""
    
    def __init__(self, llm=None):
        super().__init__(llm or ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.7))
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert product requirements analyst. Analyze the project and extract detailed requirements."),
            ("human", """Based on the following project, create comprehensive requirements:

Project Title: {title}
Project Description: {description}

Generate detailed requirements including:
1. Functional Requirements
2. Non-Functional Requirements
3. User Stories
4. Acceptance Criteria
5. Technical Constraints

Format the output in markdown.""")
        ])
        self.chain = self.prompt | self.llm
    
    async def process(self, state: AgentState) -> dict:
        response = await self.chain.ainvoke({
            "title": state["project_title"],
            "description": state["project_description"]
        })
        
        return {
            "requirements": response.content,
            **self.log_progress("需求分析完成", 25)
        }
