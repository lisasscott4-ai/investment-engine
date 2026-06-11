"""
Financials Scorer - Evaluates company financial health
"""


def calculate_financials_score(
    revenue_growth: float,
    profit_margin: float,
    debt_to_equity: float,
    current_ratio: float
) -> float:
    """
    Calculate financial health score based on key metrics.
    
    Args:
        revenue_growth: Revenue growth percentage (e.g., 15.5)
        profit_margin: Profit margin percentage (e.g., 12.0)
        debt_to_equity: Debt-to-equity ratio (lower is better)
        current_ratio: Current ratio (liquidity measure)
    
    Returns:
        Score between 0-100 where higher is better
    """
    score = 0.0
    
    # Revenue growth component (weight: 25%)
    # Positive growth is good, aim for 10%+ for full points
    revenue_score = min(100, max(0, (revenue_growth + 10) * 5))
    score += revenue_score * 0.25
    
    # Profit margin component (weight: 25%)
    # Positive margin is good, aim for 10%+ for full points
    margin_score = min(100, max(0, profit_margin * 5))
    score += margin_score * 0.25
    
    # Debt-to-equity component (weight: 25%)
    # Lower is better, ideal ratio is 0.5-1.5
    debt_score = 100 - min(100, (debt_to_equity / 2) * 100)
    score += debt_score * 0.25
    
    # Current ratio component (weight: 25%)
    # Ideal range is 1.5-3.0
    if current_ratio < 1:
        current_score = 0
    elif current_ratio > 3:
        current_score = 80
    else:
        current_score = (current_ratio / 3) * 100
    score += current_score * 0.25
    
    return round(min(100, max(0, score)), 2)


def get_financials_details(
    revenue_growth: float,
    profit_margin: float,
    debt_to_equity: float,
    current_ratio: float
) -> dict:
    """
    Get detailed financial analysis.
    
    Args:
        revenue_growth: Revenue growth percentage
        profit_margin: Profit margin percentage
        debt_to_equity: Debt-to-equity ratio
        current_ratio: Current ratio
    
    Returns:
        Dictionary with financial details and health assessment
    """
    score = calculate_financials_score(revenue_growth, profit_margin, debt_to_equity, current_ratio)
    
    # Determine health rating
    if score >= 80:
        health = "excellent"
    elif score >= 60:
        health = "good"
    elif score >= 40:
        health = "fair"
    else:
        health = "poor"
    
    return {
        "score": score,
        "health": health,
        "metrics": {
            "revenue_growth": revenue_growth,
            "profit_margin": profit_margin,
            "debt_to_equity": debt_to_equity,
            "current_ratio": current_ratio
        },
        "analysis": f"Financial health is {health}. Company has {revenue_growth}% revenue growth and {profit_margin}% profit margin."
    }
