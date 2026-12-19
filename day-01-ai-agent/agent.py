"""
A complete, working AI agent in Python.

From the CodeOnPaper reel "AI Agents Explained" (@codeonpaperyt on Instagram).

The agent runs a loop:
    THINK   -> the LLM decides the next step
    ACT     -> it calls a tool (calculator, today's date)
    OBSERVE -> the tool's result is saved to memory
    REPEAT  -> until the goal is done

Setup:
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY="your-key-here"     # Windows: set ANTHROPIC_API_KEY=your-key-here
Run:
    python agent.py
"""

import ast
import datetime
import operator
import sys

import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from your environment
MODEL = "claude-sonnet-5-5"     # change to any Claude model you have access to


# ---------------------------------------------------------------
# 1. Tools the agent can use
# ---------------------------------------------------------------
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def calculator(expression: str) -> str:
    """Safely evaluate a math expression like '12 * (3 + 4)' (no eval())."""

    def ev(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](ev(node.operand))
        raise ValueError("Unsupported expression")

    return str(ev(ast.parse(expression, mode="eval").body))


def get_date() -> str:
    """Return today's date as YYYY-MM-DD."""
    return datetime.date.today().isoformat()


TOOLS = {"calculator": calculator, "get_date": get_date}

TOOL_SPECS = [
    {
        "name": "calculator",
        "description": "Evaluate a math expression, for example '1234 * 5678'.",
        "input_schema": {
            "type": "object",
            "properties": {"expression": {"type": "string"}},
            "required": ["expression"],
        },
    },
    {
        "name": "get_date",
        "description": "Get today's date.",
        "input_schema": {"type": "object", "properties": {}},
    },
]


# ---------------------------------------------------------------
# 2. The agent loop: Think -> Act -> Observe -> Repeat
# ---------------------------------------------------------------
def agent(goal: str, max_steps: int = 10) -> str:
    memory = [{"role": "user", "content": goal}]

    for _ in range(max_steps):
        # THINK: the LLM looks at the goal + memory and decides what to do
        response = client.messages.create(
            model=MODEL,
            max_tokens=1024,
            tools=TOOL_SPECS,
            messages=memory,
        )
        memory.append({"role": "assistant", "content": response.content})

        # DONE: the LLM didn't ask for a tool, so this is the final answer
        if response.stop_reason != "tool_use":
            return "".join(b.text for b in response.content if b.type == "text")

        # ACT: run every tool the LLM asked for
        results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"🔧 {block.name}({block.input})")
                try:
                    output = TOOLS[block.name](**block.input)
                except Exception as err:  # tell the LLM what went wrong
                    output = f"Error: {err}"
                results.append(
                    {"type": "tool_result", "tool_use_id": block.id, "content": output}
                )

        # OBSERVE: save the results to memory, then loop again
        memory.append({"role": "user", "content": results})

    return "Stopped: reached the maximum number of steps."


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "What's today's date, and what is 1234 * 5678?"
    print(agent(question))
