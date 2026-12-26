
from dotenv import load_dotenv
load_dotenv()
from importlib.metadata import version
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

core_version = version("langchain_core")
graph_version = version("langgraph")

def main_function():
    print(f"LangChain Core Version: {core_version}")
    print(f"LangGraph Version: {graph_version}")

    # OpenAI Invocation
    openai_llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    openai_response = openai_llm.invoke("Say! Setup Complete in One Word")
    print(openai_response)
    
    # Anthropic Invocation
    anthropic_llm = ChatAnthropic(model_name="claude-v1", temperature=0)
    anthropic_response = anthropic_llm.invoke("Say! Setup Complete in One Word")
    print(anthropic_response)

if __name__ == "__main__":
    main_function()
