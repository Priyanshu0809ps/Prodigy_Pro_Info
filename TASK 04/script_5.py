# Create a requirements file and usage examples
requirements_content = """# Sentiment Analysis Project Requirements
# ====================================

# Core Data Processing
pandas>=1.5.0
numpy>=1.21.0

# Machine Learning and NLP
scikit-learn>=1.1.0
nltk>=3.7
textblob>=0.17.0

# Visualization
matplotlib>=3.5.0
seaborn>=0.11.0

# Web Framework (optional, for advanced deployment)
flask>=2.2.0
streamlit>=1.15.0

# Utilities
requests>=2.28.0
beautifulsoup4>=4.11.0

# Data Export
openpyxl>=3.0.0

# Development
jupyter>=1.0.0
ipython>=8.0.0
"""

# Create usage examples
usage_examples = '''"""
Sentiment Analysis Project - Usage Examples
==========================================

This file contains practical examples of how to use the sentiment analysis
implementation for different scenarios.
"""

from sentiment_analysis_implementation import SentimentAnalyzer
import pandas as pd
import json

# Example 1: Basic Analysis
def basic_sentiment_analysis():
    """
    Perform basic sentiment analysis on a dataset.
    """
    print("Example 1: Basic Sentiment Analysis")
    print("-" * 40)
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer()
    
    # Load and process data
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    # Run analysis
    sentiment_dist = analyzer.analyze_sentiment_distribution()
    entity_analysis = analyzer.analyze_entity_sentiment()
    
    # Print results
    print("Sentiment Distribution:")
    for sentiment, percentage in sentiment_dist['percentages'].items():
        print(f"  {sentiment}: {percentage:.1f}%")
    
    print("\\nTop 3 Entities by Volume:")
    top_entities = list(entity_analysis['volume_ranking'].items())[:3]
    for i, (entity, count) in enumerate(top_entities, 1):
        print(f"  {i}. {entity}: {count} mentions")


# Example 2: Entity-Specific Analysis
def entity_specific_analysis(target_entity):
    """
    Analyze sentiment for a specific entity.
    
    Args:
        target_entity (str): Entity to analyze
    """
    print(f"Example 2: Analysis for {target_entity}")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    # Filter data for specific entity
    entity_data = processed_df[processed_df['entity'] == target_entity]
    
    if len(entity_data) == 0:
        print(f"No data found for entity: {target_entity}")
        return
    
    # Analyze sentiment distribution for this entity
    entity_sentiment = entity_data['sentiment'].value_counts(normalize=True) * 100
    
    print(f"Sentiment breakdown for {target_entity}:")
    for sentiment, percentage in entity_sentiment.items():
        print(f"  {sentiment}: {percentage:.1f}%")
    
    print(f"\\nTotal mentions: {len(entity_data)}")
    
    # Sample tweets
    print(f"\\nSample tweets:")
    for sentiment in ['Positive', 'Negative', 'Neutral']:
        sample = entity_data[entity_data['sentiment'] == sentiment]
        if len(sample) > 0:
            tweet = sample.iloc[0]['Tweet_content']
            print(f"  {sentiment}: \\"{tweet}\\"")


# Example 3: Comparative Entity Analysis
def comparative_entity_analysis(entities_list):
    """
    Compare sentiment across multiple entities.
    
    Args:
        entities_list (list): List of entities to compare
    """
    print("Example 3: Comparative Entity Analysis")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    comparison_data = {}
    
    for entity in entities_list:
        entity_data = processed_df[processed_df['entity'] == entity]
        if len(entity_data) > 0:
            sentiment_dist = entity_data['sentiment'].value_counts(normalize=True) * 100
            comparison_data[entity] = {
                'total_mentions': len(entity_data),
                'positive_pct': sentiment_dist.get('Positive', 0),
                'negative_pct': sentiment_dist.get('Negative', 0),
                'neutral_pct': sentiment_dist.get('Neutral', 0)
            }
    
    print("Entity Comparison:")
    print(f"{'Entity':<12} {'Total':<8} {'Pos%':<8} {'Neg%':<8} {'Neu%':<8}")
    print("-" * 50)
    
    for entity, data in comparison_data.items():
        print(f"{entity:<12} {data['total_mentions']:<8} "
              f"{data['positive_pct']:<8.1f} {data['negative_pct']:<8.1f} "
              f"{data['neutral_pct']:<8.1f}")


# Example 4: Time Series Analysis
def time_series_analysis():
    """
    Analyze sentiment trends over time.
    """
    print("Example 4: Time Series Analysis")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    temporal_analysis = analyzer.analyze_temporal_trends()
    
    if temporal_analysis:
        print("Recent sentiment trends (last 7 days):")
        recent_trends = temporal_analysis['recent_trends']
        
        for date, sentiments in recent_trends.items():
            if isinstance(sentiments, dict):
                total = sum(sentiments.values())
                print(f"  {date}: {sentiments.get('Positive', 0)} pos, "
                      f"{sentiments.get('Negative', 0)} neg, "
                      f"{sentiments.get('Neutral', 0)} neu (total: {total})")


# Example 5: Custom Analysis with Filters
def custom_filtered_analysis():
    """
    Perform analysis with custom filters.
    """
    print("Example 5: Custom Filtered Analysis")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    # Filter criteria
    min_word_count = 5  # Tweets with at least 5 words
    exclude_neutral = True  # Exclude neutral sentiment
    
    # Apply filters
    filtered_df = processed_df.copy()
    
    if 'word_count' in filtered_df.columns:
        filtered_df = filtered_df[filtered_df['word_count'] >= min_word_count]
        print(f"Filtered to tweets with >= {min_word_count} words: {len(filtered_df)} tweets")
    
    if exclude_neutral:
        filtered_df = filtered_df[filtered_df['sentiment'] != 'Neutral']
        print(f"Excluded neutral sentiment: {len(filtered_df)} tweets")
    
    # Analyze filtered data
    if len(filtered_df) > 0:
        sentiment_dist = filtered_df['sentiment'].value_counts(normalize=True) * 100
        print("\\nFiltered sentiment distribution:")
        for sentiment, percentage in sentiment_dist.items():
            print(f"  {sentiment}: {percentage:.1f}%")
    else:
        print("No data remaining after filtering")


# Example 6: Export Results
def export_analysis_results():
    """
    Export analysis results to various formats.
    """
    print("Example 6: Export Analysis Results")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    # Create comprehensive report
    summary = analyzer.create_summary_report()
    
    # Export to JSON
    with open('detailed_sentiment_report.json', 'w') as f:
        json.dump(summary, f, indent=2, default=str)
    print("✅ Exported detailed report to detailed_sentiment_report.json")
    
    # Export processed data to CSV
    processed_df.to_csv('processed_sentiment_data_export.csv', index=False)
    print("✅ Exported processed data to processed_sentiment_data_export.csv")
    
    # Create entity summary
    entity_summary = []
    entity_analysis = analyzer.analyze_entity_sentiment()
    
    for entity in processed_df['entity'].unique():
        entity_data = processed_df[processed_df['entity'] == entity]
        sentiment_counts = entity_data['sentiment'].value_counts()
        
        entity_summary.append({
            'entity': entity,
            'total_mentions': len(entity_data),
            'positive_count': sentiment_counts.get('Positive', 0),
            'negative_count': sentiment_counts.get('Negative', 0),
            'neutral_count': sentiment_counts.get('Neutral', 0),
            'positive_percentage': (sentiment_counts.get('Positive', 0) / len(entity_data)) * 100,
            'negative_percentage': (sentiment_counts.get('Negative', 0) / len(entity_data)) * 100
        })
    
    entity_summary_df = pd.DataFrame(entity_summary)
    entity_summary_df.to_csv('entity_sentiment_summary.csv', index=False)
    print("✅ Exported entity summary to entity_sentiment_summary.csv")


# Example 7: Real-time Monitoring Setup
def setup_monitoring_alerts():
    """
    Setup basic monitoring for sentiment changes.
    """
    print("Example 7: Monitoring Setup")
    print("-" * 40)
    
    analyzer = SentimentAnalyzer()
    df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    processed_df = analyzer.preprocess_data()
    
    # Define alert thresholds
    NEGATIVE_THRESHOLD = 40.0  # Alert if >40% negative
    VOLUME_THRESHOLD = 100     # Alert if >100 mentions
    
    entity_analysis = analyzer.analyze_entity_sentiment()
    alerts = []
    
    for entity, sentiment_data in entity_analysis['sentiment_breakdown'].items():
        negative_pct = sentiment_data.get('Negative', 0)
        volume = entity_analysis['volume_ranking'].get(entity, 0)
        
        if negative_pct > NEGATIVE_THRESHOLD:
            alerts.append(f"🚨 HIGH NEGATIVE SENTIMENT: {entity} ({negative_pct:.1f}% negative)")
        
        if volume > VOLUME_THRESHOLD:
            alerts.append(f"📈 HIGH VOLUME: {entity} ({volume} mentions)")
    
    print("Current alerts:")
    if alerts:
        for alert in alerts:
            print(f"  {alert}")
    else:
        print("  No alerts at this time")
    
    print(f"\\nMonitoring thresholds:")
    print(f"  Negative sentiment: >{NEGATIVE_THRESHOLD}%")
    print(f"  Mention volume: >{VOLUME_THRESHOLD} tweets")


def main():
    """
    Run all usage examples.
    """
    print("SENTIMENT ANALYSIS PROJECT - USAGE EXAMPLES")
    print("=" * 50)
    
    # Run examples
    try:
        basic_sentiment_analysis()
        print("\\n")
        
        entity_specific_analysis("Apple")
        print("\\n")
        
        comparative_entity_analysis(["Tesla", "Apple", "Microsoft"])
        print("\\n")
        
        time_series_analysis()
        print("\\n")
        
        custom_filtered_analysis()
        print("\\n")
        
        export_analysis_results()
        print("\\n")
        
        setup_monitoring_alerts()
        
    except Exception as e:
        print(f"Error running examples: {e}")
        print("Make sure you have the sample data file: sample_twitter_sentiment_data.csv")


if __name__ == "__main__":
    main()
'''

# Save the files
with open('requirements.txt', 'w') as f:
    f.write(requirements_content)

with open('usage_examples.py', 'w') as f:
    f.write(usage_examples)

print("Additional project files created successfully!")
print("\nFiles created:")
print("📄 requirements.txt - Python dependencies")
print("📄 usage_examples.py - Practical usage examples")
print("\nProject structure summary:")
print("├── sentiment_analysis_implementation.py  # Core implementation")
print("├── usage_examples.py                     # Usage examples")
print("├── requirements.txt                      # Dependencies")
print("├── sentiment-analysis-project-guide.md   # Documentation")
print("├── sample_twitter_sentiment_data.csv     # Sample dataset")
print("├── processed_sentiment_data.csv          # Processed data")
print("└── Interactive Dashboard (deployed)       # Web application")

print("\n🎉 COMPLETE SENTIMENT ANALYSIS PROJECT READY!")
print("\nTo get started:")
print("1. Install dependencies: pip install -r requirements.txt")
print("2. Run the main implementation: python sentiment_analysis_implementation.py")
print("3. Explore examples: python usage_examples.py")
print("4. Access the interactive dashboard at the provided URL")
print("5. Read the complete guide: sentiment-analysis-project-guide.md")