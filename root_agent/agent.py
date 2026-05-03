"""Root agent configuration for market sentiment analysis.

Sets up the main AI agent with tools for stock data fetching, ticker resolution,
and news search via MCP integration. Also configures logging via MLflow and observability
via OpenTelemetry.
"""
import os

from config import MLFLOW_TRACKING_URI, MLFLOW_EXPERIMENT_NAME, TAVILY_URL

# MLflow for experiment tracking and metrics logging
import mlflow

# OpenTelemetry for distributed tracing and observability
from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor

# Configure MLflow tracking for experiment logging
mlflow.set_tracking_uri(MLFLOW_TRACKING_URI)
exp = mlflow.set_experiment(MLFLOW_EXPERIMENT_NAME)
experiment_id = exp.experiment_id

# Configure OpenTelemetry tracing exporter to send traces to MLflow
exporter = OTLPSpanExporter(
    endpoint=f"{MLFLOW_TRACKING_URI}/v1/traces",
    headers={"x-mlflow-experiment-id": str(experiment_id)},
)

# Set up trace provider and add span processor for observability
provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(exporter))
trace.set_tracer_provider(provider)


from google.adk.agents.llm_agent import Agent
# Import local tools and configurationfrom google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams
from google.adk.tools.mcp_tool import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams


from .tools.stock_data import get_stock_data
from .tools.ticker_resolution import resolve_ticker
from .output_schema import ResearchReport
from .prompt import INSTRUCTION



# Create the main agent for market sentiment analysis
root_agent = Agent(
    model='gemini-2.5-flash',  # Use Gemini 2.5 Flash for fast inference
    name='root_agent',
    description='A Market Sentiment Analysis Agent.',
    instruction=INSTRUCTION,  # Detailed workflow instructions
    output_schema=ResearchReport,  # Structured output schema
    tools=[
        # Tool for fetching current and historical stock data
        get_stock_data,
        # Tool for resolving company names to stock tickers
        resolve_ticker,
        # MCP toolset for news search via Tavily API
        MCPToolset(
            connection_params=StreamableHTTPServerParams(
                url=TAVILY_URL,
                headers={"Authorization": f"Bearer {os.getenv('TAVILY_API_KEY')}"}
            )
        )
    ]
)
