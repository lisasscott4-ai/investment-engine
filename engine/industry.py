"""
Industry Scorer - Evaluates industry strength and market position
"""


def calculate_industry_score(
    industry_growth: float,
    market_position: float,
    competitive_advantage: float
) -> float:
    """
    Calculate industry strength score.
    
    Args:
        industry_growth: Industry growth rate percentage (e.g., 8.5)
        market_position: Company's market position score 0-100
        competitive_advantage: Competitive advantage strength 0-100
    
    Returns:
        Score between 0-100 where higher is better
    """
    score = 0.0
    
    # Industry growth component (weight: 30%)
    # Normalize growth rate to 0-100 (-10% = 0, +20% = 100)
    growth_score = min(100, max(0, (industry_growth + 10) * 3.33))
    score += growth_score * 0.30
    
    # Market position component (weight: 35%)
    score += market_position * 0.35
    
    # Competitive advantage component (weight: 35%)
    score += competitive_advantage * 0.35
    
    return round(min(100, max(0, score)), 2)


def get_industry_details(
    industry_growth: float,
    market_position: float,
    competitive_advantage: float,
    industry_name: str = "Technology"
) -> dict:
    """
    Get detailed industry analysis.
    
    Args:
        industry_growth: Industry growth rate percentage
        market_position: Company's market position score (0-100)
        competitive_advantage: Competitive advantage score (0-100)
        industry_name: Name of the industry
    
    Returns:
        Dictionary with industry details and assessment
    """
    score = calculate_industry_score(industry_growth, market_position, competitive_advantage)
    
    # Determine industry strength
    if score >= 75:
        strength = "very_strong"
    elif score >= 60:
        strength = "strong"
    elif score >= 40:
        strength = "moderate"
    else:
        strength = "weak"
    
    return {
        "score": score,
        "industry": industry_name,
        "strength": strength,
        "factors": {
            "industry_growth": industry_growth,
            "market_position": market_position,
            "competitive_advantage": competitive_advantage
        },
        "outlook": f"Industry strength is {strength.replace('_', ' ')} with {industry_growth}% growth potential."
    }
