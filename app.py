"""Market Sentiment Research Report Application

A Streamlit app that uses an AI agent to generate structured investment research reports.
Users input a company name, and the agent analyzes market sentiment, stock data, and news
to produce investment recommendations.
"""
import asyncio
import json

import streamlit as st
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai.types import Content, Part

from root_agent.agent import root_agent

# Load environment variables from .env file
load_dotenv()

# Initialize session service and create an in-memory session for managing conversation state
session_service = InMemorySessionService()
session = asyncio.run(session_service.create_session(app_name="app", user_id="user_1"))

# Create a runner instance for executing the agent with the created session
runner = Runner(app_name="app", agent=root_agent, session_service=session_service)


def parse_json_response(text: str) -> dict:
    """Parse JSON response from the runner."""
    if not text:
        return {}
    return json.loads(text)


async def fetch_report(company_name: str) -> str:
    new_message = Content(parts=[Part(text=company_name)])
    
    # Send the message to the agent runner and get async response stream
    response = runner.run_async(user_id="user_1", session_id=session.id, new_message=new_message)
    final_text = ""

    async for event in response:
        if event.is_final_response():
            final_text = event.content.parts[0].text
    return final_text


def render_report(report: dict) -> None:
    if not report:
        st.warning("No report data found.")
        return

    # Display company name and stock ticker as title
    st.title(f"{report.get('company_name', 'Unknown')} ({report.get('stock_code', 'N/A')})")

    # Display key metrics in 3-column layout
    st.subheader("Key Summary")
    cols = st.columns(3)
    cols[0].metric("Current Price", report.get("current_price", "N/A"))
    cols[1].metric("Sentiment", report.get("sentiment", "N/A"))
    cols[2].metric("Recommendation", report.get("investment_recommendation", "N/A"))

    # Display price momentum metrics (7-day and 30-day changes)
    st.markdown("**Price Momentum**")
    cols = st.columns(2)
    cols[0].metric("7d Change", report.get("price_change_7d", "N/A"))
    cols[1].metric("30d Change", report.get("price_change_30d", "N/A"))

    # Display 52-week price range
    st.markdown("**52-Week Range**")
    cols = st.columns(2)
    cols[0].metric("52-Week High", report.get("fifty_two_week_high", "N/A"))
    cols[1].metric("52-Week Low", report.get("fifty_two_week_low", "N/A"))

    st.markdown("---")
    # Display market insights and news analysis
    st.markdown("### Market Insights")
    st.write(report.get("news_summary", "N/A"))
    st.write(report.get("market_implications", "N/A"))

    st.markdown("### Recommendation Rationale")
    st.write(report.get("recommendation_rationale", "N/A"))

    st.markdown("### Entities & Industry")
    st.write(f"**People:** {', '.join(report.get('people_names', [])) or 'None'}")
    st.write(f"**Places:** {', '.join(report.get('places_names', [])) or 'None'}")
    st.write(f"**Other Companies:** {', '.join(report.get('other_companies_referred', [])) or 'None'}")
    st.write(f"**Related Industries:** {', '.join(report.get('related_industries', [])) or 'None'}")

    st.markdown("---")
    st.subheader("Raw JSON Output")
    st.json(report)


def main() -> None:
    """Main application entry point for Streamlit app."""
    # Configure the Streamlit page
    st.set_page_config(page_title="Market Sentiment Research", layout="wide")
    st.title("Market Sentiment Research Report")
    st.write("Enter a company name to generate a structured investment research report.")

    # Create user input for company name and generate button
    company_name = st.text_input("Company name", value="Apple")
    generate = st.button("Generate report")

    # Handle report generation when button is clicked
    if generate:
        # Validate input
        if not company_name.strip():
            st.error("Please enter a company name.")
            return

        # Fetch and display report with error handling
        with st.spinner("Generating report..."):
            try:
                # Fetch report from the agent
                final_text = asyncio.run(fetch_report(company_name.strip()))
                # Parse JSON response
                report = parse_json_response(final_text)
                # Render formatted report in UI
                render_report(report)
            except json.JSONDecodeError:
                st.error("Unable to parse the agent response as JSON. Here is the raw output:")
                st.code(final_text)
            except Exception as exc:
                st.error(f"Failed to generate report: {exc}")


if __name__ == "__main__":
    main()
