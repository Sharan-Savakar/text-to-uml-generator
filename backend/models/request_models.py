from pydantic import BaseModel


class GenerateRequest(BaseModel):
    prompt: str
    diagram_types: list[str]