# News Aggregator with Network Diagram

A Python-based news aggregator that fetches articles from multiple RSS feeds and creates an interactive network visualization showing relationships between news sources, topics, and keywords.

## Features

- **Multi-Source News Aggregation**: Fetches news from multiple prominent sources:
  - BBC News
  - CNN
  - Reuters
  - TechCrunch
  - The Guardian
  - NPR

- **Network Visualization**: Creates a network diagram showing:
  - News sources (red nodes)
  - Common keywords/topics (teal nodes)
  - Relationships between sources and topics
  - Connections between sources covering similar topics

- **Keyword Extraction**: Automatically extracts and analyzes keywords from articles

- **Statistics & Analysis**: Provides detailed statistics about:
  - Total articles fetched
  - Articles per source
  - Network density and structure
  - Top keywords across all sources

## Installation

### Prerequisites
- Python 3.7 or higher

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install feedparser networkx matplotlib
```

## Usage

### Basic Usage

Run the news aggregator:

```bash
python news_aggregator.py
```

This will:
1. Fetch the latest news articles from all configured sources
2. Extract keywords and analyze relationships
3. Build a network graph
4. Display statistics
5. Save a network visualization as `news_network.png`

### Output

The script generates:
- **Console Output**: Statistics and top keywords
- **news_network.png**: A high-resolution network diagram showing:
  - Red nodes: News sources
  - Teal nodes: Keywords/topics
  - Edges: Relationships between sources and topics

## How It Works

### 1. News Fetching
The aggregator uses RSS feeds to fetch recent articles from multiple news sources. Each article includes:
- Title
- Summary/description
- Publication date
- Source
- Tags (when available)

### 2. Keyword Extraction
A simple but effective keyword extraction algorithm:
- Removes common stop words
- Filters short words
- Ranks words by frequency
- Identifies the most significant terms

### 3. Network Construction
The network graph is built by:
- Creating nodes for each news source
- Extracting keywords from each article
- Creating nodes for keywords shared across multiple sources
- Drawing edges between sources and their topics
- Connecting sources that cover similar topics

### 4. Visualization
Uses NetworkX and Matplotlib to create:
- Spring layout algorithm for optimal node positioning
- Color-coded nodes (red for sources, teal for keywords)
- Sized nodes based on importance
- Labeled connections showing topic relationships

## Example Output

```
NEWS AGGREGATOR STATISTICS
============================================================

Total articles fetched: 58
Number of sources: 6

Articles per source:
  BBC News: 10
  CNN: 10
  Reuters: 10
  TechCrunch: 10
  The Guardian: 10
  NPR: 8

Network nodes: 34
Network edges: 52
  - Source nodes: 6
  - Keyword nodes: 28
Network density: 0.093

Top Keywords Across All Articles:
  1. Trump: 12 mentions
  2. China: 8 mentions
  3. Market: 7 mentions
  ...
```

## Customization

### Adding More News Sources

Edit the `__init__` method in the `NewsAggregator` class to add more RSS feeds:

```python
self.feeds = {
    'BBC News': 'http://feeds.bbci.co.uk/news/rss.xml',
    'Your Source': 'https://example.com/rss',
    # Add more sources here
}
```

### Adjusting Article Count

Change the number of articles fetched per source:

```python
aggregator.fetch_news(max_articles_per_feed=20)  # Fetch 20 instead of 10
```

### Customizing Visualization

Modify the `visualize_network()` method parameters:

```python
aggregator.visualize_network(
    output_file='my_network.png',
    figsize=(20, 15)  # Larger figure
)
```

## Network Analysis Insights

The network diagram reveals:
- **Clustering**: Sources covering similar topics appear closer together
- **Bridges**: Keywords connecting different news sources
- **Coverage**: Which topics are most widely covered across sources
- **Specialization**: Source-specific topics that appear isolated

## Dependencies

- **feedparser** (6.0.10): RSS feed parsing
- **networkx** (3.2.1): Graph/network analysis and creation
- **matplotlib** (3.8.2): Visualization and plotting

## Limitations

- Uses free RSS feeds (no API keys required)
- Keyword extraction is simple frequency-based (no NLP)
- Network shows only strongly connected topics to avoid clutter
- Real-time news only (no historical data)

## Future Enhancements

Potential improvements:
- Add sentiment analysis
- Implement advanced NLP for entity recognition
- Create interactive web-based visualization
- Add temporal analysis (how topics trend over time)
- Support for custom RSS feeds
- Export network data to various formats

## Troubleshooting

### No articles fetched
- Check your internet connection
- Some RSS feeds may be temporarily unavailable
- Try reducing the number of sources

### Visualization issues
- Ensure matplotlib is properly installed
- Check that you have write permissions in the directory
- Try a smaller figure size if memory issues occur

## License

This project is open source and available for educational and personal use.

## Author

Created as a news analysis and visualization tool.
