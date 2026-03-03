import os
from openai import OpenAI

_client = None

def _get_client() -> OpenAI:
    global _client
    if _client is None:
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set. Put it in .env or your environment.")
        _client = OpenAI(api_key=api_key)
    return _client

def call_llm_with_tools(user_msg: str, tools_schema: list[dict]):
    """
    Calls OpenAI Chat Completions with tool calling enabled.
    Returns the raw response object.
    """
    client = _get_client()
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_msg}],
        tools=tools_schema,
        tool_choice="auto",
    )
    return resp