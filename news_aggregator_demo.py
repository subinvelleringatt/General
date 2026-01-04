#!/usr/bin/env python3
"""
News Aggregator with Network Diagram - Demo Version
Demonstrates the network visualization with sample news data.
This version works without requiring external network access.
"""

import networkx as nx
import matplotlib.pyplot as plt
from collections import Counter, defaultdict
import re
import warnings
warnings.filterwarnings('ignore')

class NewsAggregatorDemo:
    """Aggregates news and creates network diagrams - Demo with sample data."""

    def __init__(self):
        """Initialize the news aggregator with sample data."""
        self.feeds = {
            'BBC News': 'Sample BBC Feed',
            'CNN': 'Sample CNN Feed',
            'Reuters': 'Sample Reuters Feed',
            'TechCrunch': 'Sample TechCrunch Feed',
            'The Guardian': 'Sample Guardian Feed',
            'NPR': 'Sample NPR Feed',
        }
        self.articles = []
        self.graph = nx.Graph()
        self._load_sample_data()

    def _load_sample_data(self):
        """Load sample news articles for demonstration."""
        sample_articles = [
            # Technology news
            {'source': 'TechCrunch', 'title': 'Apple Announces New AI Features for iPhone',
             'summary': 'Apple unveiled new artificial intelligence capabilities powered by machine learning technology to enhance user experience and privacy protection.'},
            {'source': 'TechCrunch', 'title': 'Google Launches Advanced Cloud Computing Platform',
             'summary': 'Google introduces innovative cloud computing solutions with enhanced security and machine learning integration for enterprise customers.'},
            {'source': 'Reuters', 'title': 'Tech Stocks Rally on AI Innovation News',
             'summary': 'Technology stocks surge as companies invest heavily in artificial intelligence and machine learning research development.'},

            # Political news
            {'source': 'BBC News', 'title': 'World Leaders Meet for Climate Summit',
             'summary': 'International leaders gather to discuss climate change policies and environmental protection measures for sustainable development.'},
            {'source': 'CNN', 'title': 'Senate Debates Climate Change Legislation',
             'summary': 'Lawmakers discuss new environmental policies aimed at reducing carbon emissions and promoting renewable energy sources.'},
            {'source': 'The Guardian', 'title': 'Climate Activists Demand Urgent Government Action',
             'summary': 'Environmental groups pressure governments worldwide to implement stronger climate change policies and sustainability measures.'},

            # Economic news
            {'source': 'Reuters', 'title': 'Global Markets React to Economic Data',
             'summary': 'Stock markets worldwide respond to latest economic indicators showing mixed signals for global economy and investment trends.'},
            {'source': 'CNN', 'title': 'Federal Reserve Announces Interest Rate Decision',
             'summary': 'Central bank officials discuss monetary policy and interest rates amid concerns about inflation and economic growth.'},
            {'source': 'BBC News', 'title': 'Economic Growth Slows in Major Economies',
             'summary': 'Latest data shows slowdown in economic expansion across developed nations raising concerns about global economy.'},

            # Health news
            {'source': 'NPR', 'title': 'New Medical Research Breakthrough Announced',
             'summary': 'Scientists reveal significant progress in medical research with potential applications for disease treatment and healthcare improvement.'},
            {'source': 'The Guardian', 'title': 'Healthcare Systems Face Funding Challenges',
             'summary': 'Governments struggle with healthcare funding as medical costs rise and demand for quality healthcare services increases.'},
            {'source': 'BBC News', 'title': 'Global Health Officials Monitor Disease Outbreak',
             'summary': 'International health organizations coordinate response to emerging disease outbreak with focus on prevention and treatment.'},

            # Security and cyber news
            {'source': 'TechCrunch', 'title': 'Major Cybersecurity Breach Affects Millions',
             'summary': 'Large-scale cyber attack compromises user data highlighting importance of cybersecurity and digital privacy protection.'},
            {'source': 'Reuters', 'title': 'Companies Invest in Cybersecurity Infrastructure',
             'summary': 'Businesses increase spending on security measures to protect against cyber threats and data breaches.'},
            {'source': 'CNN', 'title': 'Government Strengthens Cybersecurity Policies',
             'summary': 'New legislation aims to improve national cybersecurity defenses and protect critical infrastructure from cyber attacks.'},

            # International relations
            {'source': 'BBC News', 'title': 'Diplomatic Tensions Rise Between Nations',
             'summary': 'International relations strained as countries disagree on trade policies and security arrangements.'},
            {'source': 'The Guardian', 'title': 'Trade Agreement Negotiations Continue',
             'summary': 'Officials from multiple countries work on new trade deals to boost economic cooperation and market access.'},
            {'source': 'NPR', 'title': 'United Nations Addresses Global Security Concerns',
             'summary': 'UN Security Council meets to discuss international security challenges and peacekeeping operations.'},

            # Energy and environment
            {'source': 'Reuters', 'title': 'Renewable Energy Investment Reaches Record High',
             'summary': 'Global investment in renewable energy sources including solar and wind power hits all-time high.'},
            {'source': 'The Guardian', 'title': 'Oil Prices Fluctuate on Supply Concerns',
             'summary': 'Energy markets volatile as geopolitical tensions and supply issues affect global oil production and prices.'},
            {'source': 'NPR', 'title': 'Scientists Warn About Environmental Crisis',
             'summary': 'Researchers emphasize urgent need for action on environmental protection and climate change mitigation.'},

            # Technology and privacy
            {'source': 'TechCrunch', 'title': 'New Privacy Regulations Affect Tech Giants',
             'summary': 'Technology companies adapt to stricter privacy laws protecting user data and digital rights.'},
            {'source': 'CNN', 'title': 'Social Media Platforms Face Scrutiny',
             'summary': 'Lawmakers question technology companies about data privacy practices and user protection measures.'},

            # Business and innovation
            {'source': 'Reuters', 'title': 'Startups Attract Billion Dollar Investments',
             'summary': 'Venture capital funding for innovative technology startups reaches new heights with focus on AI and cloud services.'},
            {'source': 'TechCrunch', 'title': 'Innovation in Space Technology Accelerates',
             'summary': 'Private companies make breakthroughs in space exploration and satellite technology development.'},

            # Education and research
            {'source': 'NPR', 'title': 'Universities Expand Online Learning Programs',
             'summary': 'Educational institutions invest in digital learning platforms and technology to improve student access and engagement.'},
            {'source': 'The Guardian', 'title': 'Research Funding Debate in Parliament',
             'summary': 'Government officials discuss allocation of resources for scientific research and academic programs.'},
        ]

        self.articles = sample_articles
        print(f"Loaded {len(self.articles)} sample articles for demonstration.\n")

    def extract_keywords(self, text, top_n=5):
        """Extract keywords from text using simple frequency analysis."""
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

        text = text.lower()
        text = re.sub(r'[^\w\s]', ' ', text)
        words = text.split()
        words = [w for w in words if w not in stop_words and len(w) > 3]

        word_freq = Counter(words)
        keywords = [word for word, count in word_freq.most_common(top_n)]
        return keywords

    def build_network(self):
        """Build a network graph from the news articles."""
        print("Building network graph...")

        keyword_to_sources = defaultdict(set)
        source_keywords = defaultdict(list)

        for article in self.articles:
            source = article['source']
            text = f"{article['title']} {article['summary']}"
            keywords = self.extract_keywords(text, top_n=5)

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

        top_keywords = [kw for kw, count in keyword_counts.most_common(40)]

        for keyword in top_keywords:
            if len(keyword_to_sources[keyword]) > 1:
                self.graph.add_node(keyword, node_type='keyword', size=1000)
                for source in keyword_to_sources[keyword]:
                    self.graph.add_edge(source, keyword, weight=1)

        # Add edges between sources that share keywords
        sources_list = list(self.feeds.keys())
        for i, source1 in enumerate(sources_list):
            for source2 in sources_list[i+1:]:
                shared_keywords = set(source_keywords[source1]) & set(source_keywords[source2])
                if shared_keywords:
                    weight = len(shared_keywords)
                    if weight > 2:
                        self.graph.add_edge(source1, source2, weight=weight)

        print(f"Network created with {self.graph.number_of_nodes()} nodes and {self.graph.number_of_edges()} edges.\n")
        return self.graph

    def visualize_network(self, output_file='news_network.png', figsize=(18, 14)):
        """Create and save a network visualization."""
        print("Creating network visualization...")

        plt.figure(figsize=figsize)

        source_nodes = [node for node, attr in self.graph.nodes(data=True)
                       if attr.get('node_type') == 'source']
        keyword_nodes = [node for node, attr in self.graph.nodes(data=True)
                        if attr.get('node_type') == 'keyword']

        pos = nx.spring_layout(self.graph, k=2.5, iterations=50, seed=42)

        # Draw source nodes
        nx.draw_networkx_nodes(self.graph, pos,
                              nodelist=source_nodes,
                              node_color='#FF6B6B',
                              node_size=4000,
                              alpha=0.9,
                              label='News Sources')

        # Draw keyword nodes
        nx.draw_networkx_nodes(self.graph, pos,
                              nodelist=keyword_nodes,
                              node_color='#4ECDC4',
                              node_size=1500,
                              alpha=0.7,
                              label='Keywords/Topics')

        # Draw edges
        nx.draw_networkx_edges(self.graph, pos, alpha=0.2, width=2)

        # Draw labels
        labels = {}
        for node in self.graph.nodes():
            if node in source_nodes:
                labels[node] = node
            elif node in keyword_nodes:
                labels[node] = node.capitalize()[:15]  # Truncate long keywords

        nx.draw_networkx_labels(self.graph, pos, labels, font_size=9, font_weight='bold')

        plt.title("News Aggregator Network Diagram\nRelationships between news sources and topics",
                 fontsize=18, fontweight='bold', pad=20)
        plt.legend(scatterpoints=1, loc='upper left', fontsize=14)
        plt.axis('off')
        plt.tight_layout()

        plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
        print(f"Network visualization saved to: {output_file}\n")
        return output_file

    def print_statistics(self):
        """Print statistics about the aggregated news."""
        print("=" * 60)
        print("NEWS AGGREGATOR STATISTICS")
        print("=" * 60)

        print(f"\nTotal articles: {len(self.articles)}")
        print(f"Number of sources: {len(self.feeds)}")

        print("\nArticles per source:")
        source_counts = Counter(article['source'] for article in self.articles)
        for source, count in sorted(source_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"  {source}: {count}")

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
    """Main function to run the news aggregator demo."""
    print("\n" + "=" * 60)
    print("NEWS AGGREGATOR WITH NETWORK DIAGRAM - DEMO")
    print("=" * 60 + "\n")

    aggregator = NewsAggregatorDemo()
    aggregator.build_network()
    aggregator.print_statistics()

    print("Top Keywords Across All Articles:")
    top_keywords = aggregator.get_top_keywords(20)
    for i, (keyword, count) in enumerate(top_keywords, 1):
        print(f"  {i:2d}. {keyword.capitalize():20s}: {count} mentions")
    print()

    aggregator.visualize_network('news_network.png')

    print("\nSample Articles by Topic:")
    print("-" * 60)
    topics = {
        'Technology': ['Apple', 'Google', 'AI', 'Cybersecurity'],
        'Climate': ['Climate', 'Environmental'],
        'Economy': ['Economic', 'Markets', 'Interest'],
    }

    for topic, keywords in topics.items():
        print(f"\n{topic}:")
        matching = [a for a in aggregator.articles if any(kw.lower() in a['title'].lower() for kw in keywords)]
        for article in matching[:2]:
            print(f"  - [{article['source']}] {article['title']}")

    print("\n" + "=" * 60)
    print("Demo complete! Check 'news_network.png' for visualization.")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
