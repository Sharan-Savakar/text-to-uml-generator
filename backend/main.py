from fastapi import FastAPI
from models.request_models import GenerateRequest
from services.gemini_service import generate_uml
from services.mermaid_service import json_to_mermaid
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Text-to-UML backend is running"}


@app.post("/generate")
def generate(request: GenerateRequest):

    uml_json = generate_uml(
        request.prompt,
        request.diagram_types[0]
    )

    mermaid_code = json_to_mermaid(uml_json)

    return {
        "uml_json": uml_json,
        "mermaid": mermaid_code
    }
