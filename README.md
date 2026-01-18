

This project implements a **Model Context Protocol (MCP) server** using **FastMCP** that exposes five practical tools for AI agents to use:

1. Calculator (basic math operations)
2. Timezone (current time in any timezone)
3. Unit Converter (length, weight, temperature, speed, volume, etc.)
4. Weather (current conditions via OpenWeatherMap)
5. Currency Converter (real-time exchange rates via ExchangeRate-API)

The server is modular, testable, and ready to be used by any MCP-compatible client (Claude Desktop, Cursor, custom agents, etc.).

## Features

- Modular tool structure (each tool in its own file)
- Full unit test coverage for all tools
- Mocked API testing for weather & currency
- Environment variable configuration via `.env`
- JSON-RPC over Streamable HTTP transport (port 8000)
- Clear error messages for invalid inputs or missing keys

## Requirements

### Dependencies

```bash
Python 3.10+
pip install -r requirements.txt

📋 Prerequisites
Python 3.11 or higher
pip (Python package manager)
API keys for:
OpenWeatherMap (free tier)
ExchangeRate-API (free tier)
🛠️ Installation

1. Clone the repository
2. Create and activate virtual environment
      python -m venv mcp
      mcp\Scripts\activate ---- windows

3. Install dependencies
    pip install -r requirements.txt
