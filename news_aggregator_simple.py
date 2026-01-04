#!/usr/bin/env python3
"""
News Aggregator with Network Diagram (Simplified Version)
Fetches news from multiple RSS feeds and creates a network visualization
showing relationships between sources, topics, and entities.
Uses requests and BeautifulSoup instead of feedparser for better compatibility.
"""

import requests
from bs4 import BeautifulSoup
import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter, defaultdict
from datetime import datetime
import re
import warnings
warnings.filterwarnings('ignore')

class NewsAggregator:
    """Aggregates news from multiple RSS feeds and creates network diagrams."""

    def __init__(self):
        """Initialize the news aggregator with RSS feed sources."""
        self.feeds = {
            'BBC News': 'http://feeds.bbci.co.uk/news/rss.xml',
            'CNN': 'http://rss.cnn.com/rss/edition.rss',
            'Reuters': 'http://feeds.reuters.com/reuters/topNews',
            'TechCrunch': 'https://techcrunch.com/feed/',
            'The Guardian': 'https://www.theguardian.com/world/rss',
            'NPR': 'https://feeds.npr.org/1001/rss.xml',
        }
        self.articles = []
        self.graph = nx.Graph()

    def fetch_rss_feed(self, url, timeout=10):
        """
        Fetch and parse RSS feed using requests and BeautifulSoup.

        Args:
            url: RSS feed URL
            timeout: Request timeout in seconds

        Returns:
            List of article dictionaries
        """
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, timeout=timeout, headers=headers)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, 'xml')
            if soup is None:
                soup = BeautifulSoup(response.content, 'html.parser')

            articles = []
            items = soup.find_all('item')

            for item in items:
                article = {
                    'title': item.find('title').text if item.find('title') else '',
                    'summary': (item.find('description').text if item.find('description')
                               else item.find('summary').text if item.find('summary') else ''),
                    'link': item.find('link').text if item.find('link') else '',
                    'published': item.find('pubDate').text if item.find('pubDate') else '',
                }

                # Extract category/tags
                categories = item.find_all('category')
                article['tags'] = [cat.text for cat in categories] if categories else []

                articles.append(article)

            return articles

        except Exception as e:
            print(f"    Error parsing feed: {e}")
            return []

    def fetch_news(self, max_articles_per_feed=10):
        """
        Fetch news articles from all RSS feeds.

        Args:
            max_articles_per_feed: Maximum number of articles to fetch per feed
        """
        print("Fetching news from multiple sources...")

        for source_name, feed_url in self.feeds.items():
            try:
                print(f"  - Fetching from {source_name}...")
                feed_articles = self.fetch_rss_feed(feed_url)

                for article in feed_articles[:max_articles_per_feed]:
                    article['source'] = source_name
                    self.articles.append(article)

            except Exception as e:
                print(f"  Error fetching from {source_name}: {e}")

        print(f"\nFetched {len(self.articles)} articles from {len(self.feeds)} sources.\n")
        return self.articles

    def extract_keywords(self, text, top_n=5):
        """
        Extract keywords from text using simple frequency analysis.

        Args:
            text: Input text
            top_n: Number of top keywords to return

        Returns:
            List of top keywords
        """
        # Common stop words to filter out
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'could', 'should', 'may', 'might', 'can', 'this', 'that', 'these',
            'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which',
            'who', 'when', 'where', 'why', 'how', 'said', 'says', 'than', 'into',
            'through', 'during', 'before', 'after', 'above', 'below', 'between',
            'under', 'again', 'further', 'then', 'once', 'here', 'there', 'all',
            'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'only',
            'own', 'same', 'so', 'than', 'too', 'very', 'just', 'about', 'its',
            'our', 'their', 'his', 'her', 'new', 'first', 'last', 'long', 'great',
            'little', 'own', 'other', 'old', 'right', 'big', 'high', 'different',
            'small', 'large', 'next', 'early', 'young', 'important', 'public',
            'bad', 'same', 'able'
        }

        # Clean and tokenize text
        text = text.lower()
        # Remove HTML tags if any
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'[^\w\s]', ' ', text)
        words = text.split()

        # Filter stop words and short words
        words = [w for w in words if w not in stop_words and len(w) > 3]

        # Get top keywords
        word_freq = Counter(words)
        keywords = [word for word, count in word_freq.most_common(top_n)]

        return keywords

    def build_network(self):
        """Build a network graph from the news articles."""
        print("Building network graph...")

        # Track keyword associations
        keyword_to_sources = defaultdict(set)
        source_keywords = defaultdict(list)

        for article in self.articles:
            source = article['source']
            text = f"{article['title']} {article['summary']}"

            # Extract keywords
            keywords = self.extract_keywords(text, top_n=5)

            # Add tags as keywords if available
            if article['tags']:
                keywords.extend(article['tags'][:3])

            # Store associations
            for keyword in keywords:
                keyword_to_sources[keyword].add(source)
                source_keywords[source].append(keyword)

        # Add source nodes
        for source in self.feeds.keys():
            self.graph.add_node(source, node_type='source', size=3000)

        # Add keyword nodes and edges
        keyword_counts = Counter()
        for source, keywords in source_keywords.items():
            keyword_counts.update(keywords)

        # Only add most common keywords to avoid clutter
        top_keywords = [kw for kw, count in keyword_counts.most_common(30)]

        for keyword in top_keywords:
            if len(keyword_to_sources[keyword]) > 1:  # Only keywords shared by multiple sources
                self.graph.add_node(keyword, node_type='keyword', size=1000)

                # Connect keyword to sources
                for source in keyword_to_sources[keyword]:
                    self.graph.add_edge(source, keyword, weight=1)

        # Add edges between sources that share keywords
        sources_list = list(self.feeds.keys())
        for i, source1 in enumerate(sources_list):
            for source2 in sources_list[i+1:]:
                shared_keywords = set(source_keywords[source1]) & set(source_keywords[source2])
                if shared_keywords:
                    weight = len(shared_keywords)
                    if weight > 2:  # Only add edge if significant overlap
                        self.graph.add_edge(source1, source2, weight=weight)

        print(f"Network created with {self.graph.number_of_nodes()} nodes and {self.graph.number_of_edges()} edges.\n")
        return self.graph

    def visualize_network(self, output_file='news_network.png', figsize=(16, 12)):
        """
        Create and save a network visualization.

        Args:
            output_file: Output filename for the visualization
            figsize: Figure size as (width, height)
        """
        print("Creating network visualization...")

        plt.figure(figsize=figsize)

        # Separate nodes by type
        source_nodes = [node for node, attr in self.graph.nodes(data=True)
                       if attr.get('node_type') == 'source']
        keyword_nodes = [node for node, attr in self.graph.nodes(data=True)
                        if attr.get('node_type') == 'keyword']

        # Use spring layout for better visualization
        pos = nx.spring_layout(self.graph, k=2, iterations=50, seed=42)

        # Draw source nodes (larger, colored)
        nx.draw_networkx_nodes(self.graph, pos,
                              nodelist=source_nodes,
                              node_color='#FF6B6B',
                              node_size=3000,
                              alpha=0.9,
                              label='News Sources')

        # Draw keyword nodes (smaller, different color)
        nx.draw_networkx_nodes(self.graph, pos,
                              nodelist=keyword_nodes,
                              node_color='#4ECDC4',
                              node_size=1000,
                              alpha=0.7,
                              label='Keywords/Topics')

        # Draw edges
        nx.draw_networkx_edges(self.graph, pos, alpha=0.3, width=1.5)

        # Draw labels
        labels = {}
        for node in self.graph.nodes():
            if node in source_nodes:
                labels[node] = node
            elif node in keyword_nodes:
                labels[node] = node.capitalize()

        nx.draw_networkx_labels(self.graph, pos, labels, font_size=10, font_weight='bold')

        plt.title("News Aggregator Network\nShowing relationships between news sources and topics",
                 fontsize=16, fontweight='bold', pad=20)
        plt.legend(scatterpoints=1, loc='upper left', fontsize=12)
        plt.axis('off')
        plt.tight_layout()

        # Save the figure
        plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"Network visualization saved to: {output_file}\n")

        return output_file

    def print_statistics(self):
        """Print statistics about the aggregated news."""
        print("=" * 60)
        print("NEWS AGGREGATOR STATISTICS")
        print("=" * 60)

        print(f"\nTotal articles fetched: {len(self.articles)}")
        print(f"Number of sources: {len(self.feeds)}")

        # Articles per source
        print("\nArticles per source:")
        source_counts = Counter(article['source'] for article in self.articles)
        for source, count in sorted(source_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"  {source}: {count}")

        # Network statistics
        if self.graph.number_of_nodes() > 0:
            print(f"\nNetwork nodes: {self.graph.number_of_nodes()}")
            print(f"Network edges: {self.graph.number_of_edges()}")

            source_nodes = [node for node, attr in self.graph.nodes(data=True)
                           if attr.get('node_type') == 'source']
            keyword_nodes = [node for node, attr in self.graph.nodes(data=True)
                            if attr.get('node_type') == 'keyword']

            print(f"  - Source nodes: {len(source_nodes)}")
            print(f"  - Keyword nodes: {len(keyword_nodes)}")

            if len(self.graph) > 0:
                density = nx.density(self.graph)
                print(f"Network density: {density:.3f}")

        print("=" * 60 + "\n")

    def get_top_keywords(self, n=20):
        """Get the most common keywords across all articles."""
        all_keywords = []

        for article in self.articles:
            text = f"{article['title']} {article['summary']}"
            keywords = self.extract_keywords(text, top_n=5)
            all_keywords.extend(keywords)

        keyword_counts = Counter(all_keywords)
        return keyword_counts.most_common(n)


def main():
    """Main function to run the news aggregator."""
    print("\n" + "=" * 60)
    print("NEWS AGGREGATOR WITH NETWORK DIAGRAM")
    print("=" * 60 + "\n")

    # Create aggregator instance
    aggregator = NewsAggregator()

    # Fetch news
    aggregator.fetch_news(max_articles_per_feed=10)

    if len(aggregator.articles) == 0:
        print("No articles were fetched. Please check your internet connection.")
        return

    # Build network
    aggregator.build_network()

    # Print statistics
    aggregator.print_statistics()

    # Show top keywords
    print("Top Keywords Across All Articles:")
    top_keywords = aggregator.get_top_keywords(20)
    for i, (keyword, count) in enumerate(top_keywords, 1):
        print(f"  {i}. {keyword.capitalize()}: {count} mentions")
    print()

    # Create visualization
    aggregator.visualize_network('news_network.png')

    print("News aggregation and network analysis complete!")
    print("Check 'news_network.png' for the network visualization.\n")


if __name__ == "__main__":
    main()
