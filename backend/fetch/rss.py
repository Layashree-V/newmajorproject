import feedparser

def fetch_rss():
    try:
        # Educational RSS feeds
        rss_feeds = [
            "http://feeds.bbci.co.uk/news/science_and_environment/rss.xml",
            "https://www.sciencedaily.com/rss/top/science.xml",
            "https://www.nasa.gov/rss/dyn/breaking_news.rss",
            "https://rss.nytimes.com/services/xml/rss/nyt/Science.xml",
            "https://feeds.npr.org/1007/rss.xml",  # Science
            "https://www.theguardian.com/science/rss",
            "https://www.nature.com/nature.rss",
            "https://www.sciencemag.org/rss/news_current.xml"
        ]

        all_articles = []

        for feed_url in rss_feeds[:4]:  # Limit to 4 feeds to avoid overwhelming
            try:
                print(f"Fetching RSS feed: {feed_url}")
                feed = feedparser.parse(feed_url)

                for entry in feed.entries[:5]:  # 5 articles per feed
                    title = entry.get("title", "").strip()
                    description = entry.get("summary", "").strip()

                    # Skip if no content or too short
                    if not title or len(title) < 10:
                        continue
                    if not description or len(description) < 50:
                        continue

                    # Skip non-educational content
                    title_lower = title.lower()
                    desc_lower = description.lower()

                    skip_keywords = ['celebrity', 'entertainment', 'sports', 'music', 'movie', 'fashion', 'gossip']
                    if any(keyword in title_lower or keyword in desc_lower for keyword in skip_keywords):
                        continue

                    article_data = {
                        "title": title,
                        "description": description,
                        "type": "blog",
                        "source": "rss",
                        "url": entry.get("link", ""),
                        "published_at": entry.get("published", ""),
                        "feed_source": feed_url.split('/')[-2] if '/' in feed_url else "rss"
                    }
                    all_articles.append(article_data)

            except Exception as e:
                print(f"Error fetching RSS feed {feed_url}: {e}")
                continue

        # Remove duplicates based on title
        unique_articles = []
        seen_titles = set()
        for article in all_articles:
            title_key = article['title'].lower().strip()
            if title_key not in seen_titles:
                seen_titles.add(title_key)
                unique_articles.append(article)

        print(f"Fetched {len(unique_articles)} educational articles from RSS feeds")
        return unique_articles[:12]  # Return top 12 articles

    except Exception as e:
        print(f"RSS error: {e}")
        # Return mock educational blog data if RSS fails
        return [
            {
                "title": "The Mathematics Behind Machine Learning",
                "description": "Exploring linear algebra, calculus, and probability theory that power modern AI algorithms and neural networks",
                "type": "blog",
                "source": "rss",
                "category": "mathematics"
            },
            {
                "title": "CRISPR Gene Editing: From Laboratory to Clinical Applications",
                "description": "How CRISPR-Cas9 technology is revolutionizing genetic research and moving toward treating genetic diseases in humans",
                "type": "blog",
                "source": "rss",
                "category": "biology"
            },
            {
                "title": "The Physics of Black Holes: From Einstein to Hawking",
                "description": "Understanding general relativity, event horizons, and Hawking radiation in the context of modern astrophysics",
                "type": "blog",
                "source": "rss",
                "category": "physics"
            },
            {
                "title": "Sustainable Energy Solutions for the 21st Century",
                "description": "Comprehensive analysis of renewable energy technologies, energy storage systems, and the path to carbon neutrality",
                "type": "blog",
                "source": "rss",
                "category": "environment"
            }
        ]