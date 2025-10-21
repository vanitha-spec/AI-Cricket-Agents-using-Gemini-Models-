from phi.agent import Agent, RunResponse
from phi.model.google import Gemini
from duckduckgo_search import DDGS

import os

# Set the Google API key in the environment if not already done
os.environ["GOOGLE_API_KEY"] = "AIzaSyAsTV_2hvFenU8_DIemT6_J6motxqiy7JE"

# Initialize the agent with the Gemini model
agent = Agent(
    model=Gemini(id="gemini-2.5-flash"),
    markdown=True,
)
# agent.print_response("share a 2 sentence horror story.")
# ✅ Live Cricket Match Agent
match_agent = Agent(
    name="Live Match Agent",
    model=Gemini(id="gemini-2.5-flash"),  # Using OpenAI GPT-4o
    ddgs = DDGS(),
    instructions=[
        "Search for live cricket match scores.",
        "Summarize the score, top players, and match situation.",
        "Use markdown tables for clarity."
    ],
    show_tool_calls=True,
    markdown=True,
    debug_mode=True,
)

# ✅ Player Stats Agent
player_agent = Agent(
    name="Player Stats Agent",
    model=Gemini(id="gemini-2.5-flash"),
    ddgs = DDGS(),
    instructions=[
        "Find recent cricket player statistics.",
        "Include batting and bowling stats for the last 5 matches.",
        "Use tables for formatting."
    ],
    show_tool_calls=True,
    markdown=True,
    debug_mode=True,
)

# ✅ Cricket News Agent
news_agent = Agent(
    name="Cricket News Agent",
    model=Gemini(id="gemini-2.5-flash"),
    ddgs = DDGS(),
    instructions=[
        "Find and summarize the latest cricket news.",
        "Highlight upcoming matches, injuries, and tournament updates.",
        "List headlines with sources."
    ],
    show_tool_calls=True,
    markdown=True,
    debug_mode=True,
)

# ✅ Main Cricket Team (Combining all agents)
cricket_team = Agent(
    name="Cricket Analysis Team",
    model=Gemini(id="gemini-2.5-flash"),
    team=[match_agent, player_agent, news_agent],
    instructions=[
        "Provide live match scores, player statistics, and news updates.",
        "Use structured formatting and markdown tables.",
    ],
    show_tool_calls=True,
    markdown=True,
    debug_mode=True,
)

# ✅ Run Query to Fetch Cricket Data
cricket_team.print_response(
    "Get the latest score of the India vs Australia match, recent stats for Virat Kohli, and cricket news.", 
    stream=True
)