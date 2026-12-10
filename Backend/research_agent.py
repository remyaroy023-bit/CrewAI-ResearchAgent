from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from Backend.crew import run_research
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class ResearchRequest(BaseModel):
    topic: str =Field(description="Research topic send by user")
    session_id: str

@app.post("/research-topic/")
def research_agent(request: ResearchRequest):
    print('hi')
    try:
        # Execute CrewAI
        report = run_research(request.topic)

        # Return report to n8n
        return {
            "session_id": request.session_id,
            "research_topic": request.topic,
            "report": report
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
