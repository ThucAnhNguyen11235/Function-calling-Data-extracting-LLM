import os
from dotenv import load_dotenv
load_dotenv()

from core.llm import call_llm_with_tools
from core.dispatch import ToolRegistry

from tools.plotting import plot_line, PLOT_TOOL
from tools.drawing import draw_clown_face, draw_tie
from tools.apis import get_joke
from tools.web_search import web_search
from tools.db import execute_sql
from tools.dialog_pipeline import insert_records
from tools.extract import extract_name_address_pairs

def tool_schema(name, desc, params):
    return {"type":"function","function":{"name":name,"description":desc,"parameters":params}}

TOOLS = [
    PLOT_TOOL,
    tool_schema("draw_clown_face","Draw a clown face.",{
        "type":"object",
        "properties":{
          "face_color":{"type":"string"},
          "eye_color":{"type":"string"},
          "nose_color":{"type":"string"},
          "mouth_theta_start":{"type":"number"},
          "mouth_theta_end":{"type":"number"},
          "mouth_color":{"type":"string"},
        }
    }),
    tool_schema("draw_tie","Draw a tie.",{
        "type":"object",
        "properties":{"color":{"type":"string"}}
    }),
    tool_schema("get_joke","Fetch a safe two-part joke.",{
        "type":"object",
        "properties":{"category":{"type":"string"}}
    }),
    tool_schema(
    "extract_name_address_pairs",
    "Extract names and addresses from text and return JSON with keys: names, addresses.",
    {
        "type": "object",
        "properties": {"text": {"type": "string"}},
        "required": ["text"]
    }),
    tool_schema("web_search","Search the web for up-to-date info.",{
        "type":"object",
        "properties":{"query":{"type":"string"}, "max_results":{"type":"number"}},
        "required":["query"]
    }),
    tool_schema("execute_sql","Run read-only SQL (SELECT only).",{
        "type":"object",
        "properties":{"sql":{"type":"string"}},
        "required":["sql"]
    }),
    tool_schema(
    "insert_records",
    "Insert records into the SQLite database table customer_information. You MUST provide 'records' as a list of objects.",
    {
        "type": "object",
        "properties": {
            "records": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "agent_name": {"type": "string"},
                        "customer_email": {"type": "string"},
                        "customer_order": {"type": "string"},
                        "customer_phone": {"type": "string"},
                        "customer_sentiment": {"type": "string", "enum": ["happy", "frustrated"]}
                    },
                    "required": ["agent_name", "customer_sentiment"]
                },
                "minItems": 1
            }
        },
        "required": ["records"]
    }),
]

registry = ToolRegistry()
registry.register("plot_line", plot_line)
registry.register("draw_clown_face", draw_clown_face)
registry.register("draw_tie", draw_tie)
registry.register("get_joke", get_joke)
registry.register("extract_name_address_pairs", extract_name_address_pairs)
registry.register("web_search", web_search)
registry.register("execute_sql", execute_sql)
registry.register("insert_records", insert_records)

def run_once(user_msg: str):
    resp = call_llm_with_tools(user_msg, TOOLS)
    msg = resp.choices[0].message

    if not msg.tool_calls:
        print("\nAssistant:", msg.content)
        return

    for tc in msg.tool_calls:
        result = registry.run_tool_call(tc)
        print(f"\n[Tool {tc.function.name} result]\n{result}")
'''
def ingest_dialogue_file(filepath):
    with open(filepath, "r") as f:
        dialogue = f.read()
    return dialogue
'''
if __name__ == "__main__":
    print("Toolbelt Assistant. Type 'quit' to exit.\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in {"quit","exit"}:
            break
        run_once(user)