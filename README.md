# Agentic AI with MCP, LangGraph, and Groq

This project demonstrates how to build an AI agent using LangGraph and the Model Context Protocol (MCP). The agent discovers and interacts with multiple MCP servers to perform tasks such as mathematical calculations and weather lookups. Groq's LLM is used as the reasoning engine, while MCP enables communication with external tools.

## Features

- Multi-server MCP integration
- Math MCP server
- Weather MCP server
- LangGraph ReAct agent
- Groq LLM integration
- Tool calling through MCP

## Project Structure

```text
.
├── client.py
├── mathserver.py
├── weather.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- LangGraph
- LangChain
- Model Context Protocol (MCP)
- Groq
- python-dotenv

## Installation

### Clone the repository

```bash
git clone https://github.com/<your-username>/agentic-ai-mcp-langgraph.git
cd agentic-ai-mcp-langgraph
```

### Create a virtual environment

**Windows**

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root and add your Groq API key.

```env
GROQ_API_KEY=your_groq_api_key
```

## Running the Project

Start the weather server in one terminal.

```bash
python weather.py
```

Open another terminal and run the client.

```bash
python client.py
```

## Example Queries

Math

```text
What is 245 * 17?
```

Weather

```text
What is the weather in Tokyo?
```

## Concepts Demonstrated

- Model Context Protocol (MCP)
- MCP servers and clients
- Tool calling
- LangGraph ReAct agents
- Asynchronous Python
- Multi-tool AI agents

## Future Improvements

- Integrate a real weather API
- Add web search tools
- Connect to SQL databases
- Add document retrieval (RAG)
- Build a Streamlit interface
- Add conversational memory.
