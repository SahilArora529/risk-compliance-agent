from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()
from app.ingestion.servicenow_loader import fetch_risk_controls
from app.agent.risk_agent import generate_evidence
from app.agent.api import api_router

app = FastAPI()

app.include_router(api_router)

@app.post("/run")
def run_agent():
    controls = fetch_risk_controls()
    for c in controls:
        generate_evidence(c)
    return {"status": "Evidence generated"}
