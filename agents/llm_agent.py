"""
LLM Agent - Uses LangChain with HuggingFace Hub integration

This agent uses the Mistral-7B-Instruct model from HuggingFace
to generate text responses based on user prompts.
"""

import os
from langchain_community.llms import HuggingFaceHub
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence


def create_llm_agent():
    """
    Creates and configures the LLM agent using LangChain and HuggingFace.

    Returns:
        RunnableSequence: A configured LangChain chain ready to generate responses
    """
    # Get the HuggingFace API token from environment variables
    hf_token = os.getenv("HUGGINGFACE_API_TOKEN")

    # Check if the token is available
    if not hf_token:
        raise ValueError(
            "HUGGINGFACE_API_TOKEN not found. "
            "Please set it in .env file or Streamlit secrets."
        )

    # Configure the HuggingFace Hub LLM with Mistral-7B-Instruct model
    llm = HuggingFaceHub(
        repo_id="mistralai/Mistral-7B-Instruct-v0.2",
        huggingfacehub_api_token=hf_token,
        model_kwargs={
            "temperature": 0.7,
            "max_new_tokens": 512,
            "top_p": 0.95,
        }
    )

    # Create a prompt template
    prompt = PromptTemplate(
        input_variables=["user_input"],
        template="""You are a helpful AI assistant. Please respond to the following query:

User Query: {user_input}

Your response:"""
    )

    # Create a chain using LCEL (LangChain Expression Language)
    chain = prompt | llm

    return chain


def run_llm_agent(chain, user_prompt):
    """
    Runs the LLM agent with a user prompt and returns the generated response.

    Args:
        chain: The chain created by create_llm_agent()
        user_prompt: The user's input text

    Returns:
        str: The generated response from the LLM
    """
    # Run the chain with the user's input
    response = chain.invoke({"user_input": user_prompt})

    return response


if __name__ == "__main__":
    print("Testing LLM Agent...")
    try:
        agent = create_llm_agent()
        test_response = run_llm_agent(agent, "Hello, how are you?")
        print(f"Response: {test_response}")
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure to set your HUGGINGFACE_API_TOKEN in the .env file")