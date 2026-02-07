# agent.py (replace run_agent)
import json
from llm import call_llm
from tools import calculator, read_file

memory = []

def run_agent(user_input):
    context = "\n".join(memory[-5:])
    response = call_llm(user_input, context)

    print("🤖 Raw LLM:", response)

    final = response

    # Try strict JSON parse
    if response.startswith("{") and response.endswith("}"):
        try:
            data = json.loads(response)
            tool = data.get("tool")
            tool_input = data.get("input")

            if tool == "read_file":
                content = read_file(tool_input)
                final_prompt = f"""
Here is the file content:

{content}

Summarize this clearly in 5 bullet points.
"""
                final = call_llm(final_prompt, context)

            elif tool == "calculator":
                result = calculator(tool_input)
                final = f"Result: {result}"

        except Exception as e:
            final = f"Tool parsing failed: {e}"

    memory.append(f"User: {user_input}")
    memory.append(f"Agent: {final}")

    return final
