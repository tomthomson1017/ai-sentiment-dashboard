import os
import requests
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_headlines(topic="technology", count=10):
    url = "https://newsapi.org/v2/everything"
    params = {
        "q": topic,
        "language": "en",
        "pageSize": count,
        "sortBy": "publishedAt",
        "apiKey": NEWS_API_KEY
    }
    response = requests.get(url, params=params)
    data = response.json()
    articles = data.get("articles", [])
    headlines = []
    for article in articles:
        if article.get("title") and article["title"] != "[Removed]":
            headlines.append({
                "title": article["title"],
                "source": article["source"]["name"],
                "url": article["url"]
            })
    return headlines[:count]

def analyse_sentiment(headline):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a sentiment analyser. Respond with exactly one word: Positive, Negative, or Neutral."
            },
            {
                "role": "user",
                "content": f"What is the sentiment of this headline: {headline}"
            }
        ]
    )
    return response.choices[0].message.content.strip()

def get_sentiment_data(topic="technology", count=10):
    headlines = get_headlines(topic, count)
    results = []
    for item in headlines:
        sentiment = analyse_sentiment(item["title"])
        results.append({
            "Headline": item["title"],
            "Source": item["source"],
            "Sentiment": sentiment,
            "URL": item["url"]
        })
    return results
