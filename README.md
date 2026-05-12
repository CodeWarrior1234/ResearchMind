# AssistantAI - Multi-Agent Research Pipeline

An agentic AI system built with LangGraph that 
autonomously researches topics using a Researcher → Writer → Critic 
reflection loop.

## Architecture
- **Researcher node** — uses Tavily web search tool to gather information
- **Writer node** — generates research report (handles first draft vs revision)
- **Critic node** — scores draft with structured output, provides improvements
- **Reflection loop** — iterates until score ≥ 7 or max retries reached

## Stack
- LangGraph — agent orchestration and state management
- Groq (Llama 3.1) — LLM inference
- Tavily — web search tool
- Pydantic Settings — configuration management

## Setup
```bash
cp .env.example .env
# Fill in your API keys in .env
pip install -r requirements.txt
python main.py
```

## File Structure
```
AssistantAI/
├── core/          # config, LLM setup
├── graph/         # state, nodes, edges, graph assembly
├── tools/         # web search tool
└── main.py        # entrypoint
```
