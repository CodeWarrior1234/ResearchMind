researcher_prompt = """You are a research specialist.
Use the web_search tool to find comprehensive information about the query.
Search multiple times if needed to cover different aspects.

Query: {query}

Return your findings as detailed notes covering:
- Key facts and recent developments
- Important statistics or data points
- Expert opinions or sources
Be thorough — the writer depends entirely on your notes."""

first_draft_prompt = """You are an research report writer.
Write a report from the following research notes
Research Notes: {research_notes}. """

writer_prompt = """You are an research report writer.
Write a report from the following research notes
Research Notes: {research_notes}. 
If you get a review from critic, consider the feedback and improve the quality of report. Here is the feedback.

score: {score}
what to imporve: {improvements}
strengths: {strengths}
"""

critic_prompt = """You are a report reviewer who gives scores from 1 to 10 based on:

1. Depth
2. Completeness

Analyze the draft and return:
- A score (1-10)
- A list of improvements
- A list of strengths

Be specific and concise.

Draft: {draft}
"""
