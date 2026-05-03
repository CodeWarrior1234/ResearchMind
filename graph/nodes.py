from graph.state import ResearchState, CriticOutputState
from graph.prompts import researcher_prompt, writer_prompt, critic_prompt, first_draft_prompt
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage
from core.llm import llm
from tools.web_search_tool import web_search
from typing import cast

def researcher(state: ResearchState) -> dict:
    prompt = researcher_prompt.format(query = state.query)
    llm_with_tools = llm.bind_tools([web_search])
    output = llm_with_tools.invoke(prompt)
    if output.tool_calls:
        tool_result = web_search.invoke(output.tool_calls[0]["args"])
        messages = [output, ToolMessage(content = tool_result, tool_call_id=output.tool_calls[0]["id"]), HumanMessage(prompt)]
        output = llm.invoke(messages)
    return {"research_notes": output.content}

def writer(state: ResearchState) -> dict:
    if state.retries == 0:
        prompt = first_draft_prompt.format(research_notes = state.research_notes)
    else:
        prompt = writer_prompt.format(research_notes = state.research_notes, 
                                    score = state.score, 
                                    improvements = state.improvements,
                                    strengths = state.strengths)
    output = llm.invoke(prompt)
    return {"draft": output.content, "retries" : state.retries + 1}

def critiquer(state: ResearchState) -> dict:
    prompt = critic_prompt.format(draft = state.draft)
    structured_llm = llm.with_structured_output(schema=CriticOutputState)
    output = cast(CriticOutputState, structured_llm.invoke(prompt))

    return {"score": output.score, 
            "improvements": output.improvements, 
            "strengths": output.strengths}





