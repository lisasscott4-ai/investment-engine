"""
Valuation Scorer - Evaluates stock valuation and pricing attractiveness
"""


def calculate_valuation_score(
    pe_ratio: float,
    pb_ratio: float,
    peg_ratio: float,
    dividend_yield: float = 0.0
) -> float:
    """
    Calculate valuation score based on popular valuation metrics.
    
    Args:
        pe_ratio: Price-to-earnings ratio (lower is better)
        pb_ratio: Price-to-book ratio (lower is better)
        peg_ratio: PEG ratio (lower is better)
        dividend_yield: Dividend yield percentage (higher is better)
    
    Returns:
        Score between 0-100 where higher is better
    """
    score = 0.0
    
    # P/E Ratio component (weight: 35%)
    # Ideal P/E is 15-20. Lower than 15 is undervalued, higher than 25 is overvalued
    if pe_ratio <= 0:
        pe_score = 50
    elif pe_ratio < 15:
        pe_score = 90
    elif pe_ratio < 20:
        pe_score = 80
    elif pe_ratio < 25:
        pe_score = 60
    elif pe_ratio < 30:
        pe_score = 40
    else:
        pe_score = 20
    score += pe_score * 0.35
    
    # P/B Ratio component (weight: 25%)
    # Ideal P/B is 1-3. Less than 1 is undervalued, more than 3 is overvalued
    if pb_ratio <= 0:
        pb_score = 50
    elif pb_ratio < 1:
        pb_score = 90
    elif pb_ratio < 2:
        pb_score = 80
    elif pb_ratio < 3:
        pb_score = 60
    else:
        pb_score = 30
    score += pb_score * 0.25
    
    # PEG Ratio component (weight: 20%)
    # PEG < 1 is undervalued, PEG > 2 is overvalued
    if peg_ratio <= 0:
        peg_score = 50
    elif peg_ratio < 1:
        peg_score = 90
    elif peg_ratio < 1.5:
        peg_score = 75
    elif peg_ratio < 2:
        peg_score = 50
    else:
        peg_score = 25
    score += peg_score * 0.20
    
    # Dividend Yield component (weight: 20%)
    # Higher yield is better, but normalize to reasonable range (0-10%)
    dividend_score = min(100, (dividend_yield * 10))
    score += dividend_score * 0.20
    
    return round(min(100, max(0, score)), 2)


def get_valuation_details(
    pe_ratio: float,
    pb_ratio: float,
    peg_ratio: float,
    dividend_yield: float = 0.0,
    current_price: float = 0.0
) -> dict:
    """
    Get detailed valuation analysis.
    
    Args:
        pe_ratio: Price-to-earnings ratio
        pb_ratio: Price-to-book ratio
        peg_ratio: PEG ratio
        dividend_yield: Dividend yield percentage
        current_price: Current stock price
    
    Returns:
        Dictionary with valuation details and assessment
    """
    score = calculate_valuation_score(pe_ratio, pb_ratio, peg_ratio, dividend_yield)
    
    # Determine valuation status
    if score >= 75:
        valuation = "undervalued"
    elif score >= 55:
        valuation = "fairly_valued"
    else:
        valuation = "overvalued"
    
    return {
        "score": score,
        "valuation": valuation,
        "metrics": {
            "pe_ratio": pe_ratio,
            "pb_ratio": pb_ratio,
            "peg_ratio": peg_ratio,
            "dividend_yield": dividend_yield
        },
        "current_price": current_price,
        "assessment": f"Stock appears to be {valuation.replace('_', ' ')} at current price levels."
    }
