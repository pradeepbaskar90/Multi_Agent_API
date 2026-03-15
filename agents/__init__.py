"""
Agents Package

This package contains the multi-agent system with:
- LLM Agent: Uses LangChain with HuggingFace for text generation
- Weather Agent: Fetches weather data from OpenWeather API
- News Agent: Fetches news headlines from NewsAPI
- Agent Manager: Coordinates all agents
"""

# Import main components for easy access
from .llm_agent import create_llm_agent, run_llm_agent
from .weather_agent import get_weather, format_weather_response
from .news_agent import get_news, format_news_response
from .agent_manager import (
    load_environment_variables,
    initialize_agents,
    route_request,
    check_api_keys
)

__all__ = [
    # LLM Agent
    "create_llm_agent",
    "run_llm_agent",
    # Weather Agent
    "get_weather",
    "format_weather_response",
    # News Agent
    "get_news",
    "format_news_response",
    # Agent Manager
    "load_environment_variables",
    "initialize_agents",
    "route_request",
    "check_api_keys"
]