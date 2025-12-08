import asyncio
import os
from dotenv import load_dotenv
from news_fetcher import NewsFetcher
from news_anchor import NewsAnchor
from studio import Studio

load_dotenv()

async def main():
    print("--- Starting The Niche News Anchor ---")
    
    # 1. Fetch News
    # TODO: Add user-configurable URLs
    urls = ["https://news.ycombinator.com/rss"] 
    # Hacker news- free, open RSS feed. They publish simple, structured lists of their latest headlines in a standard format.
    
    fetcher = NewsFetcher(urls)
    articles = fetcher.fetch_articles(limit_per_source=5)
    print(f"Found {len(articles)} articles.")

    # 2. Generate Script (Requires API Key)
    anchor = NewsAnchor()
    script = anchor.generate_script(articles)
    print(f"\nGenerated Script:\n{script}\n")

    # 3. Broadcast
    studio = Studio()
    await studio.record_broadcast(script, "Podcasts/todays_news.mp3")

if __name__ == "__main__":
    asyncio.run(main())
