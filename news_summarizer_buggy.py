import requests
import json
import os
from typing import List, Dict, Optional
from datetime import datetime, timedelta

API_KEY = os.getenv("API_KEY") # added API key in the OS environment variable to make the script secure
BASE_URL = "https://newsapi.org/v1/articles"

# api key validation
def validate_api_key() -> bool:
    if not API_KEY:
        print("Error: NEWS_API_KEY not found")
        return False
    return True

# added choosing a date range
def get_date_range() -> tuple:
    print("\n--- Date Range Selection ---")
    print("1. Last 7 days")
    print("2. Last 30 days")
    print("3. Custom Date Range")

    choice = input("Select option from (1-3): ").strip()
    today = datetime.now().date()
    
    if choice == "1":
        from_date = today - timedelta(7)
        to_date = today
    elif choice == "2":
        from_date = today - timedelta(30)
        to_date = today
    elif choice == "3":
        try:
            from_str = input("Enter from date (YYYY-MM-DD): ").strip()
            to_str = input("Enter to date (YYYY-MM-DD): ").strip()
            from_date = datetime.strptime(from_str, "%Y-%m-%d").date()
            to_date = datetime.strptime(to_str, "%Y-%m-%d").date()

            if from_date > to_date:
                print("Error: From Date must be before to Date")
                return get_date_range()
        except ValueError:
            print("Error: Invalid date Format. Using last 7 days.")
            from_date = today - timedelta(days=7)
            to_date = today
    else:
        print("Invalid choice. Using last 7 days.")
        from_date = today - timedelta(days=7)
        to_date = today

    return from_date.isoformat(), to_date.isoformat()

# added filtering by keyword
def get_keyword() -> str:
    keyword = input("\nEnter Search Keyword (e.g., 'technology', 'politics'): ").strip()

    if not keyword:
        print("No Keyword provided. Using default: 'news'")
        return "news"

    return keyword

def get_articles(keyword: str, from_date: str, to_date: str) -> List[Dict]: 
    # added try catch here for better error handling
    if not validate_api_key():
        return []
    
    params = {
        "q": keyword,
        "from": from_date,
        "to": to_date,
        "apiKey": API_KEY,
        "sortBy": "publishedAt"
    }
    
    try:
        print(f"\nFetching articles for '{keyword}' from {from_date} to {to_date}...")
        response = requests.get(
            BASE_URL,
            params = params
        )

        response.raise_for_status()
        data = response.json()

        if data.get("status") != "ok":
            print(f"API Error: {data.get('message', 'Unknown error')}")
            return []
        
        articles = data.get("articles", [])
        print(f"Found {len(articles)} articles")
        return articles
    
    except requests.RequestException as e:
        print(f"Failed to fetch news: {e}")
        return []


def summarize(articles: List[Dict]) -> None:
    if not articles:
        print("No articles to summarize")
        return
    
    for art in articles:
        title = art.get('title', 'N/A')
        description = art.get('description', 'N/A')
        url = art.get('url', 'N/A')
        print("Title:", title)
        print("Description:", description)
        print("URL:", url)
        print("----")


def main():
    keyword = get_keyword()
    from_date, to_date = get_date_range()
    articles = get_articles(keyword, from_date, to_date)
    summarize(articles)

if __name__ == "__main__": 
    main()
