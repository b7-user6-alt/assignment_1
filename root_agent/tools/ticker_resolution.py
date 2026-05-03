"""Tool for resolving company names to stock ticker symbols.

Uses Yahoo Finance search API to find stock tickers based on company names,
including fuzzy matching for typo tolerance.
"""
import yfinance as yf

def resolve_ticker(company_name: str):
    """
    Resolve a company name to a stock ticker.

    Args:
        company_name (str): Company name or common name (e.g., "Google", "Tesla").

    Returns:
        dict: {
            "best_guess": str | None,   # Best guess ticker symbol (e.g., "GOOGL") or None
            "candidates": list[dict]    # Optional alternatives (may be empty)
        }

    """
    op = {}
    # Clean and normalize input company name
    company_name = (company_name or "").strip()
    
    # Search for company using Yahoo Finance API with fuzzy matching enabled
    search_res = yf.Search(company_name, max_results=3, news_count=0, enable_fuzzy_query=True)
    # Extract quotes from search results
    search_res = getattr(search_res, "quotes", [])

    # Define which fields to extract from search results
    KEYS_TO_EXTRACT = ['exchange', 'shortname', 'quoteType', 'symbol', 'score', 'exchDisp']
    
    # Filter search results to only include relevant fields
    search_res = [{k:sr[k] for k in sr if k in KEYS_TO_EXTRACT} for sr in search_res]
    
    # Set best guess to first result if available, otherwise None
    op["best_guess"] = search_res[0]["symbol"] if search_res else None
    # Include all candidates for fallback options
    op["candidates"] = search_res

    return op