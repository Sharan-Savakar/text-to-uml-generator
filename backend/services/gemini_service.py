from dotenv import load_dotenv
import os
from google import genai
import json

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_uml(prompt: str, diagram_type: str):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
        Return ONLY valid JSON.
        Do not include markdown.
        Do not include Mermaid code.

        Generate a UML diagram of type: {diagram_type}

        If diagram_type is component:
        return components and relationships.

        If diagram_type is class:
        return classes and relationships.

        If diagram_type is sequence:
        return participants and messages.

        If diagram_type is activity:
        return activities and transitions.

        If diagram_type is state:
        return states and transitions.

        If diagram_type is usecase:
        return actors, use_cases and relationships.

        If diagram_type is deployment:
        return nodes and relationships.

        If diagram_type is package:
        return packages and relationships.

        Return only the fields required for the selected diagram type.

        Software description:
        {prompt}

        Example formats:

        For component diagrams:

        {{
          "diagram_type": "component",
          "components": [
            {{
              "id": "service",
              "name": "Order Service"
            }}
          ],
          "relationships": [
            {{
              "from": "service",
              "to": "database",
              "type": "uses"
            }}
          ]
        }}

        For class diagrams:

        {{
          "diagram_type": "class",
          "classes": [
            {{
              "name": "User"
            }},
            {{
              "name": "Order"
            }}
          ],
          "relationships": [
            {{
              "from": "User",
              "to": "Order",
              "type": "association"
            }}
          ]
        }}

        For sequence diagrams:

        {{
          "diagram_type": "sequence",
          "participants": [
            {{
              "name": "User"
            }},
            {{
              "name": "System"
            }}
          ],
          "messages": [
            {{
              "from": "User",
              "to": "System",
              "message": "Login"
            }}
          ]
        }}

        For activity diagrams:

        {{
          "diagram_type": "activity",
          "activities": [
            "Start",
            "Validate Login",
            "Show Dashboard",
            "End"
          ],
          "transitions": [
            {{
              "from": "Start",
              "to": "Validate Login"
            }},
            {{
              "from": "Validate Login",
              "to": "Show Dashboard"
            }}
          ]
        }}

        For state diagrams:

        {{
          "diagram_type": "state",
          "states": [
            "Pending",
            "Approved"
          ],
          "transitions": [
            {{
              "from": "Pending",
              "to": "Approved"
            }}
          ]
        }}

        For usecase diagrams:

        {{
          "diagram_type": "usecase",
          "actors": [
            {{
              "name": "Customer"
            }}
          ],
          "use_cases": [
            {{
              "name": "Place Order"
            }}
          ],
          "relationships": [
            {{
              "from": "Customer",
              "to": "Place Order"
            }}
          ]
        }}

        For deployment diagrams:

        {{
          "diagram_type": "deployment",
          "nodes": [
            {{
              "name": "Web Server"
            }},
            {{
              "name": "Database Server"
            }}
          ],
          "relationships": [
            {{
              "from": "Web Server",
              "to": "Database Server"
            }}
          ]
        }}

        For package diagrams:

        {{
          "diagram_type": "package",
          "packages": [
            {{
              "name": "Authentication"
            }},
            {{
              "name": "Orders"
            }}
          ],
          "relationships": [
            {{
              "from": "Authentication",
              "to": "Orders"
            }}
          ]
        }}
        """
    )

    cleaned = response.text.replace("```json", "").replace("```", "").strip()

    return json.loads(cleaned)