# AI with LangChain + LangGraph

#### LangChain Packages
* langchain-core -> Core Abstractions and LCEL
* langchain -> Agents, Chain, HighLevel apis
* langgraph -> Statefull agent Orchestration
* langsmith -> Tracing, Evaluation, Monitoring.
* langserve -> Deploy RESTfull API. </br>
**Integration Packages** </br>
* langchain-openAI -> OpenAI Integration
* langchain-anthropic -> Anthropic Integration
* langchain-community -> Community Integration

```
    uv init
    uv venv then activate it
    uv add langchain langchain-core langgraph langchain-openai langchain-anthropic python-dotenv
```

* load_env() reads the .env file and loads the key value pair on the os.
* We can read it through os.getenv()