import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.config import settings
from app.llm.factory import build_llm
from app.agent.executor import build_agent_executor

app = FastAPI(title="Menu Recommendation Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

llm = build_llm()

if settings.llm_provider == "mock":
    _mock_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a menu assistant. Dietary profile: {dietary_preferences}"),
        ("human", "{input}"),
    ])
    _chain = _mock_prompt | llm | StrOutputParser()
    _agent_executor = None
else:
    _agent_executor = build_agent_executor(llm)
    _chain = None


class RecommendationRequest(BaseModel):
    user_id: str
    query: str


@app.get("/health")
def health_check():
    return {"status": "UP", "llm_provider": settings.llm_provider}


@app.post("/api/v1/recommendations")
def get_recommendation(req: RecommendationRequest):
    dietary_prefs = []
    try:
        resp = requests.get(
            f"{settings.user_service_url}/api/v1/users/{req.user_id}", timeout=3
        )
        if resp.ok:
            dietary_prefs = resp.json().get("dietary_preferences", [])
    except Exception:
        pass

    prefs_str = ", ".join(dietary_prefs) if dietary_prefs else "None specified"

    if _agent_executor:
        try:
            result = _agent_executor.invoke({
                "input": req.query,
                "dietary_preferences": prefs_str,
            })
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Agent execution failed: {str(e)}")

        tools_invoked = [
            {"tool": step[0].tool, "input": step[0].tool_input}
            for step in result.get("intermediate_steps", [])
        ]
        recommendation = result["output"]
    else:
        recommendation = _chain.invoke({"input": req.query, "dietary_preferences": prefs_str})
        tools_invoked = []

    return {
        "llm_provider": settings.llm_provider,
        "query": req.query,
        "applied_dietary_profile": dietary_prefs,
        "tools_invoked": tools_invoked,
        "recommendation": recommendation,
    }
