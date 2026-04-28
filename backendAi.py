from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import dotenv

from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import BaseTool
from langchain_community.tools import DuckDuckGoSearchRun

# Load env
dotenv.load_dotenv()

app = FastAPI(title='GenAI Research API')

# Request model
class ResearchRequest(BaseModel):
    topic: str


# ✅ Custom DuckDuckGo Tool (CrewAI compatible)
class DuckDuckGoTool(BaseTool):
    name: str = "duckduckgo_search"
    description: str = "Search the internet using DuckDuckGo"

    def _run(self, query: str):
        search = DuckDuckGoSearchRun()
        return search.run(query)


@app.get("/")
def home():
    return {"message": "API is running 🚀"}


@app.post('/research')
def start_research_agent(request: ResearchRequest):
    try:
        # ✅ LLM (Groq - free)
        llm = LLM(
            model="groq/llama-3.1-8b-instant",
            api_key=os.environ.get("GROQ_API_KEY")
        )

        # ✅ Tool (fixed)
        search_tool = DuckDuckGoTool()

        # 🔍 Research Agent
        researcher = Agent(
            role='Senior Research Analyst',
            goal=f"Find latest and accurate info about {request.topic}",
            backstory="Expert researcher with 20 years experience",
            tools=[search_tool],
            llm=llm,
            allow_delegation=False,
            verbose=True
        )

        # ✍️ Writer Agent
        writer = Agent(
            role='Technical Content Writer',
            goal=f"Write a blog on {request.topic}",
            backstory="Professional writer",
            llm=llm,
            verbose=True
        )

        # 📌 Task 1
        task1 = Task(
            description=f"""
            Research the topic: {request.topic}

            RULES:
            - You MUST use duckduckgo_search tool
            - Do NOT use any other tool
            - Focus on latest trends (2025-2026)
            - Provide structured output
            """,
            expected_output="Detailed research report with bullet points",
            agent=researcher
        )

        # 📌 Task 2
        task2 = Task(
            description="""
            Write a professional blog using the research.

            Include:
            - Title
            - Introduction
            - Key Insights
            - Conclusion
            """,
            expected_output="Markdown formatted blog",
            agent=writer,
            context=[task1]
        )

        # 🤖 Crew
        crew = Crew(
            agents=[researcher, writer],
            tasks=[task1, task2],
            process=Process.sequential,
            verbose=True
        )

        result = crew.kickoff()

        return {
            "status": "success",
            "output": str(result)
        }

    except Exception as e:
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))