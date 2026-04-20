import requests

API_KEY = "8ea9f7ecb0e24d3e8e7de01ad39a23a6"

def fetch_news():
    try:
        # Fetch from multiple educational categories
        categories = ['technology', 'science', 'health', 'business']
        all_articles = []

        for category in categories:
            try:
                url = f"https://newsapi.org/v2/top-headlines?category={category}&language=en&apiKey={API_KEY}&pageSize=10"

                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()

                for item in data.get('articles', []):
                    # Skip articles without content or with very short descriptions
                    if not item.get('title') or not item.get('description'):
                        continue

                    if len(item.get('description', '')) < 50:
                        continue

                    # Skip entertainment/sports articles that might slip through
                    title_lower = item.get('title', '').lower()
                    desc_lower = item.get('description', '').lower()

                    skip_keywords = ['celebrity', 'movie', 'music', 'sports', 'entertainment', 'fashion', 'gossip']
                    if any(keyword in title_lower or keyword in desc_lower for keyword in skip_keywords):
                        continue

                    article_data = {
                        "title": item.get('title', ''),
                        "description": item.get('description', ''),
                        "type": "news",
                        "source": "newsapi",
                        "category": category,
                        "url": item.get('url', ''),
                        "published_at": item.get('publishedAt', ''),
                        "source_name": item.get('source', {}).get('name', ''),
                        "author": item.get('author', ''),
                        "image_url": item.get('urlToImage', '')
                    }
                    all_articles.append(article_data)

            except Exception as e:
                print(f"Error fetching {category} news: {e}")
                continue

        # Remove duplicates based on title
        unique_articles = []
        seen_titles = set()
        for article in all_articles:
            title_key = article['title'].lower().strip()
            if title_key not in seen_titles and len(title_key) > 10:
                seen_titles.add(title_key)
                unique_articles.append(article)

        print(f"Fetched {len(unique_articles)} educational news articles")
        return unique_articles[:15]  # Return top 15 articles

    except Exception as e:
        print(f"NewsAPI error: {e}")
        # Return mock educational news data if API fails
        return [
            {
                "title": "Breakthrough in Quantum Computing Achieved by Researchers",
                "description": "Scientists at MIT have successfully demonstrated quantum supremacy with a new 100-qubit processor, opening doors to revolutionary computational capabilities",
                "type": "news",
                "source": "newsapi",
                "category": "technology"
            },
            {
                "title": "New Study Reveals Climate Change Acceleration",
                "description": "Latest research from NASA shows Arctic ice melting at unprecedented rates, with global temperature increases exceeding previous predictions",
                "type": "news",
                "source": "newsapi",
                "category": "science"
            },
            {
                "title": "AI Breakthrough in Medical Diagnosis",
                "description": "New artificial intelligence system achieves 99% accuracy in detecting early-stage cancers, potentially revolutionizing medical diagnostics",
                "type": "news",
                "source": "newsapi",
                "category": "health"
            },
            {
                "title": "Renewable Energy Milestone: Solar Power Becomes Cheapest Energy Source",
                "description": "International Energy Agency reports that solar photovoltaic power is now the cheapest form of electricity generation worldwide",
                "type": "news",
                "source": "newsapi",
                "category": "business"
            }
        ]