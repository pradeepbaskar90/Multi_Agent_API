"""
LangChain Multi-Agent AI System - Main Streamlit Application

This is the main application file that provides a web interface
for interacting with three AI agents:
1. LLM Chat Agent - Uses Mistral-7B-Instruct for text generation
2. Weather Agent - Fetches current weather using Open-Meteo API (free, no API key)
3. News Agent - Fetches news headlines from RSS feeds (free, no API key)

The app is built with Streamlit and uses environment variables
for API key management (supports both local .env and Streamlit Cloud secrets).
"""

import streamlit as st
import os

# Import the agent manager functions
# These handle initializing and routing requests to the correct agent
from agents import (
    initialize_agents,
    route_request,
    check_api_keys
)


def main():
    """
    Main function that runs the Streamlit application.

    This function sets up the UI, handles user input,
    and displays results from the various agents.
    """

    # Set page configuration for a nice looking app
    st.set_page_config(
        page_title="LangChain Multi-Agent AI System",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Display the main title and description
    st.title("🤖 LangChain Multi-Agent AI System")
    st.markdown("""
    Welcome to the LangChain Multi-Agent AI System! This application uses three specialized
    AI agents to help you with different tasks. Select an agent from the sidebar to get started.

    **Note:** Weather and News agents are FREE and don't require API keys!
    Only the LLM Chat requires a HuggingFace token.
    """)

    # Add a divider for visual separation
    st.divider()

    # Check API keys status and display warning if LLM key is missing
    keys_status = check_api_keys()
    llm_key_missing = keys_status.get("HUGGINGFACE_API_TOKEN") == "missing"

    if llm_key_missing:
        st.warning(
            "⚠️ **Missing API Key:** HUGGINGFACE_API_TOKEN is required for LLM Chat. "
            "Weather and News work without any API keys! "
            "Please configure your HuggingFace token."
        )

    # Initialize agents at the start of the app
    # This is done once and stored in session state for efficiency
    if "agents_initialized" not in st.session_state:
        with st.spinner("Initializing AI agents..."):
            try:
                # Try to initialize the agents
                # This will fail if HUGGINGFACE_API_TOKEN is not set
                agents = initialize_agents()
                st.session_state.agents = agents
                st.session_state.agents_initialized = True
            except Exception as e:
                st.error(f"Failed to initialize agents: {str(e)}")
                st.session_state.agents_initialized = False
                st.session_state.agents = {"ready": False, "error": str(e)}

    # Create the sidebar for agent selection
    st.sidebar.title("🔧 Agent Selection")
    st.sidebar.markdown("Choose an agent to interact with:")

    # Sidebar radio button to select which agent to use
    # This determines what UI elements are shown and what agent is called
    selected_agent = st.sidebar.radio(
        "Select Agent:",
        ["LLM Chat", "Weather", "News"],
        label_visibility="collapsed"
    )

    # Add some spacing in the sidebar
    st.sidebar.markdown("---")

    # Display API key status in the sidebar
    st.sidebar.subheader("🔑 API Key Status")
    for key, status in keys_status.items():
        # Show different icons based on status
        if status == "set":
            st.sidebar.success(f"✅ {key.replace('_', ' ')}")
        elif status == "not_needed":
            st.sidebar.info(f"🔓 {key.replace('_', ' ')} (Free)")
        else:
            st.sidebar.error(f"❌ {key.replace('_', ' ')}")

    # Main content area - different UI for each agent
    if selected_agent == "LLM Chat":
        # Show the LLM Chat interface
        render_llm_chat()
    elif selected_agent == "Weather":
        # Show the Weather interface
        render_weather()
    elif selected_agent == "News":
        # Show the News interface
        render_news()


def render_llm_chat():
    """
    Renders the LLM Chat interface.

    This provides a simple text input where users can type prompts
    and receive generated text from the Mistral model.
    """
    st.header("💬 LLM Chat")
    st.markdown("Ask any question or give a prompt to the AI assistant.")

    # Check if agents were initialized successfully
    if not st.session_state.get("agents", {}).get("ready"):
        st.error("LLM Agent is not available. Please check your HuggingFace API token.")
        return

    # Get the LLM chain from session state
    llm_chain = st.session_state.agents.get("llm")

    # Create a text input for the user's prompt
    user_prompt = st.text_area(
        "Enter your prompt:",
        height=100,
        placeholder="e.g., Explain quantum computing in simple terms"
    )

    # Create a submit button
    if st.button("Generate Response", type="primary", key="llm_btn"):
        # Check if user entered a prompt
        if user_prompt.strip():
            # Show a loading spinner while generating
            with st.spinner("🤔 Thinking... Generating response..."):
                try:
                    # Route the request to the LLM agent
                    result = route_request(
                        agent_type="llm",
                        agent_data={
                            "prompt": user_prompt,
                            "llm_chain": llm_chain
                        }
                    )

                    # Display the result
                    if result.get("success"):
                        st.success("Response generated successfully!")
                        st.markdown("### 📝 Response:")
                        st.write(result["response"])
                    else:
                        st.error(f"Error: {result.get('error', 'Unknown error')}")

                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        else:
            st.warning("Please enter a prompt first.")

    # Add some example prompts for users to try
    with st.expander("💡 Example Prompts"):
        st.markdown("""
        - Explain machine learning in simple terms
        - Write a short poem about artificial intelligence
        - What are the benefits of using LangChain?
        - Give me a recipe for chocolate chip cookies
        - Summarize the history of the internet
        """)


def render_weather():
    """
    Renders the Weather interface.

    This provides a text input for entering a city name
    and displays the current weather data using Open-Meteo API.
    """
    st.header("🌤️ Weather Agent")
    st.markdown("Enter a city name to get the current weather information.")

    st.info("🔓 This feature uses Open-Meteo API - completely FREE, no API key needed!")

    # Create a text input for the city name
    city = st.text_input(
        "Enter city name:",
        placeholder="e.g., London, New York, Tokyo",
        key="weather_city"
    )

    # Create a button to fetch weather
    if st.button("Get Weather", type="primary", key="weather_btn"):
        # Check if user entered a city name
        if city.strip():
            # Show a loading spinner while fetching
            with st.spinner(f"🌍 Fetching weather for {city}..."):
                try:
                    # Route the request to the Weather agent
                    result = route_request(
                        agent_type="weather",
                        agent_data={"city": city}
                    )

                    # Display the result
                    if result.get("success"):
                        st.success(f"Weather information for {city}!")
                        st.markdown(result["response"])
                    else:
                        st.error(f"Error: {result.get('error', 'Unknown error')}")

                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        else:
            st.warning("Please enter a city name first.")

    # Add some example cities for users to try
    with st.expander("🌍 Try these cities"):
        st.markdown("""
        - London, UK
        - New York, USA
        - Tokyo, Japan
        - Paris, France
        - Sydney, Australia
        - Dubai, UAE
        """)


def render_news():
    """
    Renders the News interface.

    This displays news headlines from RSS feeds (BBC, CNN, NPR, etc.)
    """
    st.header("📰 News Agent")
    st.markdown("Get the latest top headlines from popular news sources.")

    st.info("🔓 This feature uses RSS feeds - completely FREE, no API key needed!")

    # Create a slider to select number of headlines (1-10)
    num_headlines = st.slider(
        "Number of headlines:",
        min_value=1,
        max_value=10,
        value=5,
        help="Select how many news headlines to display"
    )

    # Create a button to fetch news
    if st.button("Get News", type="primary", key="news_btn"):
        # Show a loading spinner while fetching
        with st.spinner("📡 Fetching latest headlines..."):
            try:
                # Route the request to the News agent
                result = route_request(
                    agent_type="news",
                    agent_data={"count": num_headlines}
                )

                # Display the result
                if result.get("success"):
                    st.success(f"Found {result['raw_data']['total_results']} articles!")
                    st.markdown(result["response"])

                    # Add a note about the news sources
                    st.caption("Sources: BBC News, Reuters, CNN, NPR, The Guardian")
                else:
                    st.error(f"Error: {result.get('error', 'Unknown error')}")

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")


# This standard Python pattern ensures the main function runs
# when the script is executed directly (not imported as a module)
if __name__ == "__main__":
    main()