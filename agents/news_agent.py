"""
News Agent - Fetches news headlines from RSS feeds

This agent fetches top headlines from various RSS news feeds.
It uses feedparser to parse the feeds, so NO API key is required.

RSS (Really Simple Syndication) is a free way to get news content
from many sources without needing an API key.
"""

import feedparser


# List of reliable RSS news feeds
RSS_FEEDS = [
    {
        "name": "BBC News",
        "url": "https://feeds.bbci.co.uk/news/rss.xml"
    },
    {
        "name": "Reuters",
        "url": "https://www.reutersagency.com/feed/?best-topics=tech"
    },
    {
        "name": "CNN",
        "url": "http://rss.cnn.com/rss/edition.rss"
    },
    {
        "name": "NPR",
        "url": "https://feeds.npr.org/1001/rss.xml"
    },
    {
        "name": "The Guardian",
        "url": "https://www.theguardian.com/world/rss"
    }
]


def get_news(top_headlines=5):
    """
    Fetches top news headlines from RSS feeds.

    This function doesn't require an API key - it uses RSS feeds
    which are freely available from news sources.

    Args:
        top_headlines (int): Number of headlines to fetch (default: 5)

    Returns:
        dict: A dictionary containing the list of news articles,
              or an error message if the request fails
    """
    try:
        all_headlines = []

        # Parse each RSS feed
        for feed_info in RSS_FEEDS:
            try:
                # Parse the RSS feed
                feed = feedparser.parse(feed_info["url"])

                # Check if the feed was parsed successfully
                if feed.bozo == 0 and feed.entries:
                    source_name = feed_info["name"]

                    # Get the title from feed metadata or use source name
                    if hasattr(feed, 'feed') and hasattr(feed.feed, 'title'):
                        source_name = feed.feed.title

                    # Extract headline from each entry
                    for i, entry in enumerate(feed.entries[:top_headlines]):
                        headline = {
                            "title": entry.get("title", "No title"),
                            "link": entry.get("link", ""),
                            "source": source_name,
                            "published": entry.get("published", "")
                        }
                        all_headlines.append(headline)

            except Exception as e:
                # Continue to next feed if one fails
                continue

        # Sort by publication date (most recent first)
        # If no date available, put at the end
        all_headlines.sort(
            key=lambda x: x.get("published", ""),
            reverse=True
        )

        if not all_headlines:
            return {
                "success": False,
                "error": "Could not fetch any news headlines. Please check your internet connection."
            }

        # Limit to the requested number of headlines
        limited_headlines = all_headlines[:top_headlines]

        # Add numbering
        numbered_headlines = []
        for i, headline in enumerate(limited_headlines, 1):
            numbered_headlines.append({
                "number": i,
                "title": headline["title"],
                "link": headline["link"],
                "source": headline["source"],
                "published": headline["published"]
            })

        return {
            "success": True,
            "total_results": len(all_headlines),
            "headlines": numbered_headlines
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Error fetching news: {str(e)}"
        }


def format_news_response(news_data, num_headlines=5):
    """
    Formats the news data into a user-friendly string.

    Args:
        news_data (dict): The news data from get_news()
        num_headlines (int): Number of headlines to display

    Returns:
        str: A formatted string with news headlines
    """
    if not news_data.get("success"):
        return f"Error: {news_data.get('error', 'Unknown error')}"

    headlines = news_data.get("headlines", [])

    # Build the response string
    response = "📰 Top Headlines\n"
    response += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"

    for article in headlines[:num_headlines]:
        # Add each headline with number, title, and source
        response += f"{article['number']}. **{article['title']}**\n"
        response += f"   📍 Source: {article['source']}\n"

        response += "\n"

    response += "\n📡 Sources: BBC News, Reuters, CNN, NPR, The Guardian"

    return response


if __name__ == "__main__":
    # Simple test to verify the agent works
    print("Testing News Agent...")
    try:
        result = get_news(5)
        print(format_news_response(result))
    except Exception as e:
        print(f"Error: {e}")