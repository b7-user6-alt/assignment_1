"""Configuration constants for the application.

Contains URLs and credentials for external services used by the market sentiment analyzer.
"""

# Tavily MCP server URL for news search and content extraction
TAVILY_URL="https://mcp.tavily.com/mcp/"

# MLflow tracking server URI for experiment tracking and logging
MLFLOW_TRACKING_URI="http://20.81.137.57"

# MLflow experiment name for organizing model runs and metrics
MLFLOW_EXPERIMENT_NAME="market_sentiment-adk"