# Day 1: AI Agents Explained 🤖

Code from the **AI Agents Explained** reel and the **AI Agent Cheat Sheet** carousel by [@codeonpaperyt](https://www.instagram.com/codeonpaperyt/).

## What is an AI agent?

**AI agent = LLM + Tools + Memory + Goal**

A chatbot *tells* you how to do something. An agent *does it*. It runs in a loop:

| Step | What happens | In the code |
|---|---|---|
| 1. Think | The LLM plans the next step | `client.messages.create(...)` |
| 2. Act | It uses a tool or runs code | `TOOLS[block.name](**block.input)` |
| 3. Observe | It saves the result to memory | `memory.append(...)` |
| Repeat | Until the goal is done | `if response.stop_reason != "tool_use": return ...` |

## Files

| File | What it is |
|---|---|
| [`agent.py`](agent.py) | **Full working agent** with two tools: a safe calculator and today's date |
| [`agent_pattern.py`](agent_pattern.py) | The 7-line pattern from the slides (for learning, not runnable on its own) |

## Run it

```bash
pip install -r ../requirements.txt

# macOS / Linux
export ANTHROPIC_API_KEY="your-key-here"
# Windows (Command Prompt)
set ANTHROPIC_API_KEY=your-key-here

python agent.py
# or ask your own question:
python agent.py "What is 15% of 2499, and what day is it today?"
```

Get an API key at [console.anthropic.com](https://console.anthropic.com/). API calls are paid per use, but one run of this script costs very little.

**Example output**

```
🔧 get_date({})
🔧 calculator({'expression': '1234 * 5678'})
Today is ... and 1234 × 5678 = 7,006,652.
```

## Try this next

1. Add a new tool, for example `read_file(path)` that returns a file's text.
2. Add it to `TOOLS` and `TOOL_SPECS`.
3. Ask the agent a question that needs it.

Got stuck? Comment on the reel or DM [@codeonpaperyt](https://www.instagram.com/codeonpaperyt/).
