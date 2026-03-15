"""
Agent Manager - Initializes and manages all agents

This module acts as a central coordinator that:
1. Initializes all agents (LLM, Weather, News)
2. Routes user requests to the correct agent
3. Provides a unified interface for interacting with all agents
"""

import os
from dotenv import load_dotenv

# Import individual agents using relative imports
# These are the specialized agents that handle different tasks
from .llm_agent import create_llm_agent, run_llm_agent
from .weather_agent import get_weather, format_weather_response
from .news_agent import get_news, format_news_response


def load_environment_variables():
    """
    Loads environment variables from .env file.

    This function looks for a .env file in the project root
    and loads the variables defined there into the environment.

    Returns:
        bool: True if .env was loaded successfully, False otherwise
    """
    # Try to load .env file (won't fail if file doesn't exist)
    load_dotenv()

    # Return True to indicate the function completed
    return True


def initialize_agents():
    """
    Initializes all agents and returns them in a dictionary.

    This function:
    1. Loads environment variables
    2. Creates the LLM agent using LangChain
    3. Returns a dictionary containing all initialized agents

    Returns:
        dict: A dictionary containing initialized agents
              {
                  "llm": LLMChain instance,
                  "ready": boolean indicating if initialization was successful
              }

    Note:
        Weather and News agents don't require API keys (they use free APIs)
    """
    # Load environment variables first
    load_environment_variables()

    # Check for LLM API key (HuggingFace token is required)
    hf_token = os.getenv("HUGGINGFACE_API_TOKEN")

    if not hf_token:
        return {
            "llm": None,
            "ready": False,
            "error": "HUGGINGFACE_API_TOKEN is required for LLM Chat but not set"
        }

    # Create the LLM agent
    # This uses LangChain with HuggingFace Hub integration
    llm_chain = create_llm_agent()

    # Return all agents in a dictionary
    return {
        "llm": llm_chain,
        "ready": True,
        "error": None
    }


def route_request(agent_type, agent_data):
    """
    Routes a user request to the appropriate agent.

    This function acts as a router that takes the agent type
    and data, then calls the correct agent to handle the request.

    Args:
        agent_type (str): The type of agent to use
                          Options: "llm", "weather", "news"
        agent_data (dict): Data needed by the agent
                          - For "llm": {"prompt": "user's question"}
                          - For "weather": {"city": "city name"}
                          - For "news": {"count": number of headlines}

    Returns:
        dict: Result from the agent containing success status and response
    """
    try:
        # Route based on agent type
        if agent_type == "llm":
            # Handle LLM/Chat agent request
            # The user wants to generate text using the LLM
            prompt = agent_data.get("prompt", "")

            if not prompt:
                return {
                    "success": False,
                    "error": "No prompt provided"
                }

            # Get the LLM agent from the data
            llm_chain = agent_data.get("llm_chain")

            if not llm_chain:
                return {
                    "success": False,
                    "error": "LLM agent not initialized"
                }

            # Run the LLM agent
            response = run_llm_agent(llm_chain, prompt)

            return {
                "success": True,
                "response": response
            }

        elif agent_type == "weather":
            # Handle Weather agent request
            # The user wants to get weather for a city
            # Note: Weather uses Open-Meteo API which is FREE (no API key needed)
            city = agent_data.get("city", "")

            if not city:
                return {
                    "success": False,
                    "error": "No city provided"
                }

            # Get weather data from the API (no API key required)
            weather_result = get_weather(city)

            if weather_result.get("success"):
                # Format the weather data for display
                formatted = format_weather_response(weather_result)
                return {
                    "success": True,
                    "response": formatted,
                    "raw_data": weather_result
                }
            else:
                # Return the error from the weather API
                return {
                    "success": False,
                    "error": weather_result.get("error", "Unknown error")
                }

        elif agent_type == "news":
            # Handle News agent request
            # The user wants to get news headlines
            # Note: News uses RSS feeds which are FREE (no API key needed)
            count = agent_data.get("count", 5)

            # Get news from RSS feeds (no API key required)
            news_result = get_news(count)

            if news_result.get("success"):
                # Format the news data for display
                formatted = format_news_response(news_result, count)
                return {
                    "success": True,
                    "response": formatted,
                    "raw_data": news_result
                }
            else:
                # Return the error from the news fetcher
                return {
                    "success": False,
                    "error": news_result.get("error", "Unknown error")
                }

        else:
            # Unknown agent type
            return {
                "success": False,
                "error": f"Unknown agent type: {agent_type}"
            }

    except Exception as e:
        # Handle any unexpected errors
        return {
            "success": False,
            "error": f"Error processing request: {str(e)}"
        }


def check_api_keys():
    """
    Checks which API keys are set in environment variables.

    This function is useful for validation and for showing users
    which API keys are available.

    Note:
        - Weather (Open-Meteo) and News (RSS feeds) don't need API keys
        - Only LLM Chat requires HUGGINGFACE_API_TOKEN

    Returns:
        dict: Status of each API key
              {
                  "HUGGINGFACE_API_TOKEN": "set" or "missing",
                  "OPENWEATHER_API_KEY": "not_needed",
                  "NEWS_API_KEY": "not_needed"
              }
    """
    # Ensure environment variables are loaded
    load_environment_variables()

    # Check each key
    # Note: Weather uses Open-Meteo (free), News uses RSS (free)
    keys_status = {
        "HUGGINGFACE_API_TOKEN": "set" if os.getenv("HUGGINGFACE_API_TOKEN") else "missing",
        "OPENWEATHER_API_KEY": "not_needed",
        "NEWS_API_KEY": "not_needed"
    }

    return keys_status


if __name__ == "__main__":
    # Simple test of the agent manager
    print("Testing Agent Manager...")

    # Check API keys
    print("\nAPI Keys Status:")
    keys = check_api_keys()
    for key, status in keys.items():
        print(f"  {key}: {status}")

    # Try to initialize agents
    print("\nInitializing Agents...")
    agents = initialize_agents()

    if agents.get("ready"):
        print("Agents initialized successfully!")
    else:
        print(f"Failed to initialize: {agents.get('error')}")