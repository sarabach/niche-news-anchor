import feedparser
from dataclasses import dataclass
import os
import certifi

# Fix for Mac SSL issues
# My Python version doesn't trust diferent sites 
os.environ['SSL_CERT_FILE'] = certifi.where()
from typing import List

@dataclass
class Article:
    title: str
    link: str
    published: str
    summary: str
    source: str

class NewsFetcher:
    def __init__(self, rss_urls: List[str]):
        """
        Initialize the NewsFetcher with a list of RSS feed URLs.
        """
        self.rss_urls = rss_urls

    def fetch_articles(self, limit_per_source: int = 3) -> List[Article]:
        """
        Fetch and parse articles from the configured RSS feeds.
        Returns a combined list of articles.
        """
        all_articles = []

        for url in self.rss_urls:
            try:
                print(f"Fetching from {url}...")
                # feedparser- downloads raw XML data, normalizes the format, returns nice clean python dictionary (feed) 
                feed = feedparser.parse(url)
                
                # Extract source title (e.g., "TechCrunch")
                source_title = feed.feed.get('title', 'Unknown Source')

                for entry in feed.entries[:limit_per_source]:
                    # Handle different summary fields (some feeds use 'description', some 'summary')
                    summary_text = getattr(entry, 'summary', getattr(entry, 'description', 'No summary available.'))
                    
                    # Clean up basic HTML from summary if needed, but for now specific extraction is fine
                    article = Article(
                        title=entry.get('title', 'No Title'),
                        link=entry.get('link', '#'),
                        published=entry.get('published', 'Unknown Date'),
                        summary=summary_text,
                        source=source_title
                    )
                    all_articles.append(article)
                    
            except Exception as e:
                print(f"Error fetching {url}: {e}")

        return all_articles

if __name__ == "__main__":
    # Test run
    test_feeds = [
        "https://techcrunch.com/feed/",
        "https://news.ycombinator.com/rss"
    ]
    fetcher = NewsFetcher(test_feeds)
    articles = fetcher.fetch_articles()
    for art in articles:
        print(f"- [{art.source}] {art.title}")
