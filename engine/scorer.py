"""
Main Stock Scorer - Combines all scoring factors into a comprehensive ranking
"""

from engine.momentum import calculate_momentum_score, get_momentum_details
from engine.financials import calculate_financials_score, get_financials_details
from engine.sentiment import calculate_sentiment_score, get_sentiment_details
from engine.industry import calculate_industry_score, get_industry_details
from engine.valuation import calculate_valuation_score, get_valuation_details


class StockScorer:
    """
    Main scoring engine that combines multiple factors to rank stocks.
    
    Factors and weights:
    - Momentum: 20% (price trends)
    - Financials: 25% (financial health)
    - Sentiment: 20% (market sentiment)
    - Industry: 15% (industry strength)
    - Valuation: 20% (pricing attractiveness)
    """
    
    # Weights for each factor
    WEIGHTS = {
        "momentum": 0.20,
        "financials": 0.25,
        "sentiment": 0.20,
        "industry": 0.15,
        "valuation": 0.20
    }
    
    def __init__(self, stock_symbol: str):
        """Initialize scorer for a specific stock."""
        self.stock_symbol = stock_symbol
    
    def calculate_overall_score(
        self,
        momentum_score: float,
        financials_score: float,
        sentiment_score: float,
        industry_score: float,
        valuation_score: float
    ) -> float:
        """
        Calculate overall stock score from individual factor scores.
        
        Args:
            momentum_score: Momentum factor score (0-100)
            financials_score: Financials factor score (0-100)
            sentiment_score: Sentiment factor score (0-100)
            industry_score: Industry factor score (0-100)
            valuation_score: Valuation factor score (0-100)
        
        Returns:
            Overall score between 0-100
        """
        overall_score = (
            momentum_score * self.WEIGHTS["momentum"] +
            financials_score * self.WEIGHTS["financials"] +
            sentiment_score * self.WEIGHTS["sentiment"] +
            industry_score * self.WEIGHTS["industry"] +
            valuation_score * self.WEIGHTS["valuation"]
        )
        
        return round(overall_score, 2)
    
    def get_rating(self, score: float) -> str:
        """Convert score to a rating."""
        if score >= 80:
            return "Strong Buy"
        elif score >= 70:
            return "Buy"
        elif score >= 60:
            return "Hold"
        elif score >= 40:
            return "Sell"
        else:
            return "Strong Sell"
    
    def get_color(self, score: float) -> str:
        """Get color code for visualization."""
        if score >= 80:
            return "green"
        elif score >= 70:
            return "light_green"
        elif score >= 60:
            return "yellow"
        elif score >= 40:
            return "orange"
        else:
            return "red"
    
    def score_stock(
        self,
        # Momentum inputs
        price_history: list,
        # Financials inputs
        revenue_growth: float,
        profit_margin: float,
        debt_to_equity: float,
        current_ratio: float,
        # Sentiment inputs
        social_media_sentiment: float,
        news_sentiment: float,
        analyst_rating: float,
        # Industry inputs
        industry_growth: float,
        market_position: float,
        competitive_advantage: float,
        industry_name: str = "Technology",
        # Valuation inputs
        pe_ratio: float = 0.0,
        pb_ratio: float = 0.0,
        peg_ratio: float = 0.0,
        dividend_yield: float = 0.0,
        current_price: float = 0.0
    ) -> dict:
        """
        Comprehensive stock scoring with all factors.
        
        Returns:
            Dictionary with detailed scoring breakdown and recommendation
        """
        
        # Calculate individual factor scores
        momentum_score = calculate_momentum_score(price_history)
        financials_score = calculate_financials_score(
            revenue_growth, profit_margin, debt_to_equity, current_ratio
        )
        sentiment_score = calculate_sentiment_score(
            social_media_sentiment, news_sentiment, analyst_rating
        )
        industry_score = calculate_industry_score(
            industry_growth, market_position, competitive_advantage
        )
        valuation_score = calculate_valuation_score(
            pe_ratio, pb_ratio, peg_ratio, dividend_yield
        )
        
        # Calculate overall score
        overall_score = self.calculate_overall_score(
            momentum_score,
            financials_score,
            sentiment_score,
            industry_score,
            valuation_score
        )
        
        # Get rating
        rating = self.get_rating(overall_score)
        color = self.get_color(overall_score)
        
        # Build comprehensive report
        return {
            "stock_symbol": self.stock_symbol,
            "overall_score": overall_score,
            "rating": rating,
            "color": color,
            "scores": {
                "momentum": momentum_score,
                "financials": financials_score,
                "sentiment": sentiment_score,
                "industry": industry_score,
                "valuation": valuation_score
            },
            "weights": self.WEIGHTS,
            "details": {
                "momentum": get_momentum_details(price_history),
                "financials": get_financials_details(
                    revenue_growth, profit_margin, debt_to_equity, current_ratio
                ),
                "sentiment": get_sentiment_details(
                    social_media_sentiment, news_sentiment, analyst_rating
                ),
                "industry": get_industry_details(
                    industry_growth, market_position, competitive_advantage, industry_name
                ),
                "valuation": get_valuation_details(
                    pe_ratio, pb_ratio, peg_ratio, dividend_yield, current_price
                )
            }
        }
    
    def rank_stocks(self, stocks_data: list) -> list:
        """
        Rank multiple stocks and return them sorted by overall score.
        
        Args:
            stocks_data: List of dictionaries, each containing:
                - stock_symbol
                - All scoring parameters
        
        Returns:
            Sorted list of stocks with their scores
        """
        scored_stocks = []
        
        for stock in stocks_data:
            scorer = StockScorer(stock["stock_symbol"])
            score = scorer.score_stock(**stock)
            scored_stocks.append(score)
        
        # Sort by overall_score in descending order
        scored_stocks.sort(key=lambda x: x["overall_score"], reverse=True)
        
        return scored_stocks
