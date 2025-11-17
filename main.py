"""Entry point for the FastAPI application."""
import logging
from typing import Any, Dict

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from agents.news_agent import NewsAgent
from utils.email_sender import EmailSender
from utils.newsapi_client import NewsApiClient
from utils.tavily_client import TavilyClient
from workflow.coordinator import WorkflowCoordinator
from workflow.steps.email_step import EmailStep
from workflow.steps.grounding_step import GroundingStep
from workflow.steps.input_step import InputStep
from workflow.steps.output_step import OutputStep
from workflow.steps.websearch_step import WebSearchStep

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class WorkflowRequest(BaseModel):
    question: str
    email: str


app = FastAPI(title="News Workflow Agent")


def create_agent() -> NewsAgent:
    """Factory for building the agent with all dependencies."""
    tavily_client = TavilyClient()
    newsapi_client = NewsApiClient()
    email_sender = EmailSender()

    steps = [
        InputStep(),
        WebSearchStep(tavily_client, newsapi_client),
        GroundingStep(),
        EmailStep(email_sender),
        OutputStep(),
    ]

    coordinator = WorkflowCoordinator(steps)
    return NewsAgent(coordinator)


agent = create_agent()


@app.post("/workflow")
def run_workflow(request: WorkflowRequest) -> Dict[str, Any]:
    try:
        return agent.handle_question(request.dict())
    except Exception as exc:  # final catch for returning HTTP error
        logger.exception("Workflow failed")
        raise HTTPException(status_code=400, detail=str(exc))
