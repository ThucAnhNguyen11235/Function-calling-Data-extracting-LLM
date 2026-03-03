import os
from dotenv import load_dotenv
load_dotenv()

from core.llm import call_llm_with_tools
from core.dispatch import ToolRegistry

from tools.plotting import plot_line, PLOT_TOOL
from tools.drawing import draw_clown_face, draw_tie
from tools.apis import get_joke
from tools.web_search import web_search
from tools.extract import extract_name_address_pairs
from tools.db import initialize_db, execute_sql
from tools.knowledge import update_knowledge
from tools.dialog_extract import extract_customer_fields
from tools.dialog_io import load_dialog_file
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
    "initialize_db",
    "Initialize the SQLite database and create the customer_information table.",
    {"type": "object", "properties": {}}
),

tool_schema(
    "load_dialog_file",
    "Load a dialogue text file (default data/dialog.txt) and return its content.",
    {
        "type": "object",
        "properties": {"filepath": {"type": "string"}},
    }
),

tool_schema(
    "extract_customer_fields",
    "Extract customer support fields from a dialogue and return JSON: {records:[{agent_name, customer_email, customer_order, customer_phone, customer_sentiment}]}",
    {
        "type": "object",
        "properties": {"dialogue": {"type": "string"}},
        "required": ["dialogue"]
    }
),

tool_schema(
    "update_knowledge",
    "Insert records into the SQLite table customer_information. REQUIRED: 'records' (list of objects).",
    {
        "type": "object",
        "properties": {
            "records": {
                "type": "array",
                "minItems": 1,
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
                }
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
registry.register("initialize_db", initialize_db)
registry.register("load_dialog_file", load_dialog_file)
registry.register("extract_customer_fields", extract_customer_fields)
registry.register("update_knowledge", update_knowledge)

def run_once(user_msg: str):
    messages = [
        {
            "role": "system",
            "content": (
                "You are a strict data pipeline assistant. "
                "If dialogue is provided, you must:\n"
                "1) call load_dialog_file if a file is mentioned\n"
                "2) call extract_customer_fields\n"
                "3) call update_knowledge with the extracted records\n"
                "Do not roleplay."
            )
        },
        {"role": "user", "content": user_msg}
    ]

    for _ in range(5):
        resp = call_llm_with_tools(messages, TOOLS)
        msg = resp.choices[0].message

        if not msg.tool_calls:
            print("\nAssistant:", msg.content)
            return

        # ✅ append the assistant message that contains tool_calls
        messages.append(msg)

        for tc in msg.tool_calls:
            result = registry.run_tool_call(tc)
            print(f"\n[Tool {tc.function.name} result]\n{result}")

            tool_call_id = getattr(tc, "id", None)
            if tool_call_id is None and isinstance(tc, dict):
                tool_call_id = tc.get("id")
            if tool_call_id is None:
                raise RuntimeError(f"Tool call missing id: {tc}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call_id,
                "content": str(result)
            })

    print("\nAssistant: Stopped after max tool steps.")
    
if __name__ == "__main__":
    print("Toolbelt Assistant. Type 'quit' to exit.\n")
    while True:
        user = input("You: ").strip()
        if user.lower() in {"quit", "exit"}:
            break
        run_once(user)