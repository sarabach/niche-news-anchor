# Niche News Anchor: Walkthrough

## What It Does
A python application that:
1.  **Fetches** the top 5 tech news stories from Hacker News.
2.  **Writes** a witty 30-second broadcast script using Gemini AI.
3.  **Broadcasts** the script to an audio file.

## How to Run It
Run the main script from your terminal:
```bash
python main.py
```

## Output
The script will generate an audio file in the same directory.
-   **Primary Goal**: `todays_news.mp3` (using Neural Voice)
-   **Current Fallback**: `todays_news.m4a` (using macOS System Voice)

To listen to your broadcast immediately:
```bash
afplay todays_news.mp3
```

## Configuration
-   **News Source**: Edit [main.py](file:///Users/saraboylan/.gemini/antigravity/scratch/niche_news_anchor/main.py) to change the `urls` list (e.g., to ESPN or BBC).
-   **Personality**: Edit [news_anchor.py](file:///Users/saraboylan/.gemini/antigravity/scratch/niche_news_anchor/news_anchor.py) to change the AI prompt (e.g., "You are a pirate news anchor").

## Project Structure
Here is what each file actually does:

1.  **`main.py` (The Director)**
    *   This is the start button. It wakes up the other three bots and tells them to do their job in order.
    
2.  **`news_fetcher.py` (The Reporter)**
    *   Goes out to the internet (Hacker News) and gathers the raw facts.
    *   It cleans up the data so the AI can read it easily.

3.  **`news_anchor.py` (The Brain)**
    *   Takes the raw facts and uses Gemini AI to write a script.
    *   This is where the "Personality" lives (e.g., witty, serious, pirate).

4.  **`studio.py` (The Voice)**
    *   Takes the written script and turns it into audio.
    *   Uses Google's Neural Voice for high quality, or your Mac's system voice as a backup.
