import os
import google.generativeai as genai
from typing import List
# from news_fetcher import Article # Import deferred to avoid circular dependency issues during setup

class NewsAnchor:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY") # this is the 'brain'
        if not self.api_key:
            print("Warning: No Gemini API Key found. Set GEMINI_API_KEY env var.")
        else:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-flash-latest')

    def generate_script(self, articles: List) -> str:
        """
        Takes all of the provided articles and uses the AI to summarize them 
        into a single broadcast script.
        """
        if not self.api_key:
            return "Error: No API Key configured."
        
        # Simple prompt construction
        context = "\n".join([f"- {a.source}: {a.title} ({a.summary[:100]}...)" for a in articles]) # gather info from articles
        prompt = f"""
        You are a charismatic news anchor. 
        Summarize the following tech news into a quick, witty 30-second broadcast script.
        Don't use special characters or emojis, just spoken text.
        
        News Items:
        {context}
        """
        
        response = self.model.generate_content(prompt)
        return response.text
