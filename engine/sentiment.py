"""
Sentiment Scorer - Evaluates market sentiment and news sentiment for stocks
"""


def calculate_sentiment_score(
    social_media_sentiment: float,
    news_sentiment: float,
    analyst_rating: float
) -> float:
    """
    Calculate sentiment score based on multiple sentiment sources.
    
    Args:
        social_media_sentiment: Score 0-100 (0=very negative, 100=very positive)
        news_sentiment: Score 0-100 (0=very negative, 100=very positive)
        analyst_rating: Score 0-100 (0=strong sell, 100=strong buy)
    
    Returns:
        Score between 0-100 where higher is better
    """
    # Weighted average of sentiment sources
    sentiment_score = (
        social_media_sentiment * 0.3 +  # 30% weight
        news_sentiment * 0.4 +           # 40% weight
        analyst_rating * 0.3              # 30% weight
    )
    
    return round(sentiment_score, 2)


def get_sentiment_details(
    social_media_sentiment: float,
    news_sentiment: float,
    analyst_rating: float
) -> dict:
    """
    Get detailed sentiment analysis.
    
    Args:
        social_media_sentiment: Social media sentiment score (0-100)
        news_sentiment: News sentiment score (0-100)
        analyst_rating: Analyst rating score (0-100)
    
    Returns:
        Dictionary with sentiment details and assessment
    """
    score = calculate_sentiment_score(social_media_sentiment, news_sentiment, analyst_rating)
    
    # Determine sentiment direction
    if score >= 70:
        sentiment = "very_positive"
    elif score >= 55:
        sentiment = "positive"
    elif score >= 45:
        sentiment = "neutral"
    elif score >= 30:
        sentiment = "negative"
    else:
        sentiment = "very_negative"
    
    return {
        "score": score,
        "sentiment": sentiment,
        "sources": {
            "social_media_sentiment": social_media_sentiment,
            "news_sentiment": news_sentiment,
            "analyst_rating": analyst_rating
        },
        "interpretation": f"Overall market sentiment is {sentiment.replace('_', ' ')}."
    }
