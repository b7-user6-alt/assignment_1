"""Output schema for market sentiment research reports.

Defines the structured format for AI agent analysis output using Pydantic models.
"""
from pydantic import BaseModel, Field
from typing import List, Optional

class ResearchReport(BaseModel):
    """Structured market sentiment research report.
    
    Contains comprehensive analysis including stock data, market sentiment,
    entity extraction, and investment recommendations.
    """
    # Company identification
    company_name: str
    stock_code: str

    # Stock price metrics
    current_price: float
    price_change_7d: str  # Percentage change as string (e.g., "+2.4%")
    price_change_30d: str  # Percentage change as string (e.g., "-1.1%")
    fifty_two_week_high: Optional[float] = None
    fifty_two_week_low: Optional[float] = None

    # Sentiment analysis
    news_summary: str  # Concise summary of recent news and major events
    sentiment: str = Field(description="Positive, Neutral, or Negative")
    confidence_score: float = Field(ge=0.0, le=1.0)  # Confidence in sentiment assessment

    # Named entity extraction from news
    people_names: List[str]  # Notable people mentioned in news
    places_names: List[str]  # Notable places mentioned in news
    other_companies_referred: List[str]  # Other companies mentioned
    related_industries: List[str]  # Industries related to the company

    # Investment analysis
    market_implications: str  # How events may impact the company/sector
    investment_recommendation: str = Field(description="Buy, Hold, or Avoid")
    recommendation_rationale: str  # Explanation for the recommendation