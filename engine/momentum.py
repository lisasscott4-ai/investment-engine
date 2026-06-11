"""
Momentum Scorer - Evaluates stock price momentum and trends
"""


def calculate_momentum_score(price_history: list) -> float:
    """
    Calculate momentum score based on price trends.
    
    Args:
        price_history: List of prices from oldest to newest (e.g., last 30 days)
    
    Returns:
        Score between 0-100 where higher is better
    """
    if not price_history or len(price_history) < 2:
        return 50.0  # Default score if insufficient data
    
    # Calculate percentage change
    price_change_pct = ((price_history[-1] - price_history[0]) / price_history[0]) * 100
    
    # Normalize to 0-100 scale (-50% change = 0, +50% change = 100)
    momentum_score = min(100, max(0, 50 + price_change_pct))
    
    return round(momentum_score, 2)


def get_momentum_details(price_history: list) -> dict:
    """
    Get detailed momentum information.
    
    Args:
        price_history: List of prices from oldest to newest
    
    Returns:
        Dictionary with momentum details
    """
    if not price_history or len(price_history) < 2:
        return {
            "score": 50.0,
            "change_percent": 0.0,
            "trend": "neutral",
            "details": "Insufficient data"
        }
    
    price_change = price_history[-1] - price_history[0]
    price_change_pct = (price_change / price_history[0]) * 100
    
    # Determine trend
    if price_change_pct > 10:
        trend = "strong_uptrend"
    elif price_change_pct > 0:
        trend = "uptrend"
    elif price_change_pct > -10:
        trend = "downtrend"
    else:
        trend = "strong_downtrend"
    
    return {
        "score": round(min(100, max(0, 50 + price_change_pct)), 2),
        "change_percent": round(price_change_pct, 2),
        "trend": trend,
        "current_price": price_history[-1],
        "previous_price": price_history[0]
    }
