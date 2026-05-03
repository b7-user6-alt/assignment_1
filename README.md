# Market Sentiment Research Report

A Streamlit application that generates structured investment research reports from a single company name input. The app uses a Google ADK-powered AI agent with stock-data and news-search tools to create a market sentiment summary, price momentum metrics, entity extraction, and an investment recommendation.

## Features

- Resolve company names to stock tickers using Yahoo Finance
- Fetch recent stock prices, 7-day / 30-day momentum, and 52-week range
- Search recent news through a Tavily MCP toolset
- Produce a structured JSON research report
- Display results in a clean Streamlit dashboard with key metrics and raw JSON

## Project Structure

- `app.py` - Streamlit application entry point and UI logic
- `config.py` - External service URLs and tracking configuration
- `root_agent/agent.py` - AI agent definition and tool configuration
- `root_agent/prompt.py` - Instruction prompt controlling agent behavior
- `root_agent/output_schema.py` - Pydantic schema for the research report
- `root_agent/tools/stock_data.py` - Stock data fetcher using `yfinance`
- `root_agent/tools/ticker_resolution.py` - Company name to ticker resolution tool

## Dependencies

This project depends on:

- Python 3.10+ (recommended)
- Streamlit
- python-dotenv
- google-adk
- google-genai
- yfinance
- pandas
- pydantic
- opentelemetry-api
- opentelemetry-sdk
- mlflow

## Setup

1. Clone the repository or open the workspace.
2. Create and activate a Python virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install streamlit python-dotenv google-adk google-genai yfinance pandas pydantic opentelemetry-api opentelemetry-sdk mlflow
```

4. Create a `.env` file in the repository root with your Tavily API key:

```text
GOOGLE_GENAI_USE_VERTEXAI=0
GOOGLE_API_KEY=<your_google_api_key>
TAVILY_API_KEY=<your_tavily_api_key>
```

5. If using Google ADK/GenAI, ensure your Google credentials are configured in the environment.

## Running the App

Start the Streamlit app with:

```bash
streamlit run app.py
```

Then open the URL shown in the terminal (usually `http://localhost:8501`).

## Usage

1. Enter a company name in the input field, for example `Apple`.
2. Click `Generate report`.
3. The app will resolve the ticker, fetch stock metrics, query news, and display:
   - current price
   - sentiment and recommendation
   - price momentum
   - 52-week range
   - market insights and rationale
   - raw JSON output

## Notes

- The AI agent is guided by a strict workflow in `root_agent/prompt.py`.
- The report schema is enforced by `root_agent/output_schema.py`.
- If the agent response cannot be parsed as JSON, the raw text is shown for debugging.
- `config.py` contains optional MLflow and tracing configuration that is currently disabled by default.