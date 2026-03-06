from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.agents.base_agent import BaseAgent, AgentState
from app.config import settings

class CompetitorAgent(BaseAgent):
    """Agent for analyzing competitors and market landscape"""
    
    def __init__(self, llm=None):
        super().__init__(llm or ChatOpenAI(model=settings.OPENAI_MODEL, temperature=0.7))
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an expert market analyst. Conduct thorough competitor analysis."),
            ("human", """Based on the following project, analyze the competitive landscape:

Project Title: {title}
Project Description: {description}

Generate comprehensive competitor analysis including:
1. Direct Competitors (3-5 companies/products)
2. Indirect Competitors
3. Competitive Advantages
4. Market Gaps and Opportunities
5. Feature Comparison Matrix
6. Pricing Analysis

Format the output in markdown.""")
        ])
        self.chain = self.prompt | self.llm
    
    async def process(self, state: AgentState) -> dict:
        response = await self.chain.ainvoke({
            "title": state["project_title"],
            "description": state["project_description"]
        })
        
        return {
            "competitor_analysis": response.content,
            **self.log_progress("竞品分析完成", 75)
        }
