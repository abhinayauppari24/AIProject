import re
from llm.cohere_llm import get_llm
import json
from rich import print
llm = get_llm()

def extract_json(text: str):
    """
    Removes ```json ``` markdown fences and extracts JSON
    """
    # Remove ```json and ```
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)

    # Extract JSON object
    match = re.search(r"\{[\s\S]*\}", text)
    if not match:
        raise ValueError("No JSON object found in LLM output")

    return match.group(0)

def planner_agent(task: str):

    try:
        messages = [
            {
                'role': 'system',
                'content': """
                    You are a Planner Agent.
                    Convert the user task into a JSON plan.

                    Schema:
                    {{
                        "steps": [
                            {{
                                "action": "tool_name",
                                "input": "string"
                            }}
                        ]
                    }}

                    Available tools:
                    - github_search
                    - weather_lookup

                    Return ONLY valid JSON.
                """
            },
            {
                'role': 'user',
                'content': task
            }
        ]

        response = llm.invoke(messages)
        json_text = extract_json(response.content)
        plan = json.loads(json_text)

        return plan
    except Exception as e:
        print(f"Error in planner_agent: {e}")
        return {"error": str(e)}