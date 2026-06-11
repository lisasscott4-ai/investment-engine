from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from engine.scorer import StockScorer

app = FastAPI(
    title="Investment Engine API",
    description="Stock scoring and ranking engine powered by multiple factors",
    version="1.0.0"
)


# ============ Request/Response Models ============

class StockScoringRequest(BaseModel):
    """Request model for scoring a single stock."""
    stock_symbol: str
    
    # Momentum data
    price_history: List[float]
    
    # Financial metrics
    revenue_growth: float
    profit_margin: float
    debt_to_equity: float
    current_ratio: float
    
    # Sentiment metrics
    social_media_sentiment: float
    news_sentiment: float
    analyst_rating: float
    
    # Industry metrics
    industry_growth: float
    market_position: float
    competitive_advantage: float
    industry_name: str = "Technology"
    
    # Valuation metrics
    pe_ratio: float = 0.0
    pb_ratio: float = 0.0
    peg_ratio: float = 0.0
    dividend_yield: float = 0.0
    current_price: float = 0.0


class BulkScoringRequest(BaseModel):
    """Request model for scoring multiple stocks."""
    stocks: List[StockScoringRequest]


# ============ Endpoints ============

@app.get("/")
def home():
    """Welcome endpoint."""
    return {
        "message": "Investment Engine API running 🚀",
        "version": "1.0.0",
        "endpoints": {
            "score_single": "/api/score",
            "score_multiple": "/api/score-bulk",
            "documentation": "/docs"
        }
    }


@app.post("/api/score")
def score_stock(request: StockScoringRequest) -> dict:
    """
    Score a single stock based on multiple factors.
    
    Returns comprehensive scoring breakdown with individual factor scores
    and an overall recommendation (Strong Buy, Buy, Hold, Sell, Strong Sell).
    """
    scorer = StockScorer(request.stock_symbol)
    
    result = scorer.score_stock(
        # Momentum
        price_history=request.price_history,
        # Financials
        revenue_growth=request.revenue_growth,
        profit_margin=request.profit_margin,
        debt_to_equity=request.debt_to_equity,
        current_ratio=request.current_ratio,
        # Sentiment
        social_media_sentiment=request.social_media_sentiment,
        news_sentiment=request.news_sentiment,
        analyst_rating=request.analyst_rating,
        # Industry
        industry_growth=request.industry_growth,
        market_position=request.market_position,
        competitive_advantage=request.competitive_advantage,
        industry_name=request.industry_name,
        # Valuation
        pe_ratio=request.pe_ratio,
        pb_ratio=request.pb_ratio,
        peg_ratio=request.peg_ratio,
        dividend_yield=request.dividend_yield,
        current_price=request.current_price
    )
    
    return result


@app.post("/api/score-bulk")
def score_bulk_stocks(request: BulkScoringRequest) -> dict:
    """
    Score and rank multiple stocks.
    
    Returns list of stocks ranked by overall score (best first).
    """
    stocks_data = [stock.dict() for stock in request.stocks]
    
    # Use the first stock's scorer to rank all
    scorer = StockScorer("PORTFOLIO")
    ranked_stocks = scorer.rank_stocks(stocks_data)
    
    return {
        "total_stocks": len(ranked_stocks),
        "stocks": ranked_stocks,
        "top_pick": ranked_stocks[0] if ranked_stocks else None
    }


@app.get("/api/help")
def get_help():
    """Get information about the scoring factors and how they work."""
    return {
        "scoring_factors": {
            "momentum": {
                "weight": "20%",
                "description": "Evaluates price trends and momentum",
                "inputs": ["price_history (list of prices from oldest to newest)"]
            },
            "financials": {
                "weight": "25%",
                "description": "Assesses financial health and stability",
                "inputs": [
                    "revenue_growth (percentage)",
                    "profit_margin (percentage)",
                    "debt_to_equity (ratio)",
                    "current_ratio (ratio)"
                ]
            },
            "sentiment": {
                "weight": "20%",
                "description": "Combines market, social media, and analyst sentiment",
                "inputs": [
                    "social_media_sentiment (0-100)",
                    "news_sentiment (0-100)",
                    "analyst_rating (0-100)"
                ]
            },
            "industry": {
                "weight": "15%",
                "description": "Evaluates industry strength and market position",
                "inputs": [
                    "industry_growth (percentage)",
                    "market_position (0-100)",
                    "competitive_advantage (0-100)"
                ]
            },
            "valuation": {
                "weight": "20%",
                "description": "Assesses if stock is undervalued or overvalued",
                "inputs": [
                    "pe_ratio (Price-to-Earnings)",
                    "pb_ratio (Price-to-Book)",
                    "peg_ratio (PEG ratio)",
                    "dividend_yield (percentage)"
                ]
            }
        },
        "ratings": {
            "80-100": "Strong Buy",
            "70-79": "Buy",
            "60-69": "Hold",
            "40-59": "Sell",
            "0-39": "Strong Sell"
        }
    }
