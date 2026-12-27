"""MarketsEasy Clone API starter.
All returned quotes are explicitly DEMO values. Replace with a licensed provider
before presenting any data as live or using it for decisions.
"""
from datetime import datetime, timezone
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="MarketsEasy Clone API", version="1.0.0", description="Educational market analytics starter API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

DEMO_INDICES = [
    {"symbol":"NIFTY 50","value":25280.40,"change":-245.60,"change_pct":-0.96},
    {"symbol":"SENSEX","value":82179.20,"change":-786.10,"change_pct":-0.95},
    {"symbol":"BANK NIFTY","value":62977.10,"change":-13.40,"change_pct":-0.02},
    {"symbol":"FIN NIFTY","value":28273.35,"change":-105.40,"change_pct":-0.37},
]

@app.get("/api/health")
def health():
    return {"status":"ok","service":"marketseasy-clone-api","timestamp":datetime.now(timezone.utc).isoformat()}

@app.get("/api/market/indices")
def indices():
    return {"mode":"DEMO","as_of":datetime.now(timezone.utc).isoformat(),"items":DEMO_INDICES}

@app.get("/api/market/stocks")
def stocks():
    return {"mode":"DEMO","items":[
        {"symbol":"RELIANCE","name":"Reliance Industries","price":1245.60,"change_pct":1.82,"sector":"Energy"},
        {"symbol":"HDFCBANK","name":"HDFC Bank","price":1728.40,"change_pct":0.94,"sector":"Banking"},
        {"symbol":"INFY","name":"Infosys","price":1845.20,"change_pct":-1.14,"sector":"IT"},
    ]}

class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1000)

@app.post("/api/education/ask")
def educational_question(payload: AskRequest):
    return {"mode":"PLACEHOLDER","question":payload.question,"message":"AI provider is not configured. Add a server-side AI integration to enable generated educational explanations."}
