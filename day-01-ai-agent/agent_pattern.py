"""
The 7-line AI agent PATTERN shown on the CodeOnPaper slides.

This file shows the idea only. `llm` and `run_tool` are placeholders,
so it does not run on its own. See agent.py for the full working version.
"""


def agent(goal):
    memory = []
    while True:
        step = llm.plan(goal, memory)           # THINK
        if step.done: return step.answer        # stop when the goal is reached
        result = run_tool(step)                 # ACT
        memory.append(result)                   # OBSERVE
