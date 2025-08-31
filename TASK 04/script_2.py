# Create a comprehensive sentiment analysis implementation with all components
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
import string
from collections import Counter
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Text preprocessing functions
def clean_tweet(text):
    """Clean and preprocess tweet text"""
    # Remove URLs
    text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)
    
    # Remove user mentions and hashtags
    text = re.sub(r'@\w+|#\w+', '', text)
    
    # Remove special characters and digits
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    return text

def extract_features(text):
    """Extract features from text for analysis"""
    features = {}
    
    # Text length
    features['length'] = len(text)
    features['word_count'] = len(text.split())
    
    # Special characters count
    features['exclamation_count'] = text.count('!')
    features['question_count'] = text.count('?')
    features['uppercase_count'] = sum(1 for c in text if c.isupper())
    
    return features

# Load and preprocess data
print("Loading and preprocessing the sentiment analysis dataset...")
df = pd.read_csv('sample_twitter_sentiment_data.csv')

# Convert timestamp to datetime
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date

# Clean tweets
df['cleaned_tweet'] = df['Tweet_content'].apply(clean_tweet)

# Extract features
feature_df = pd.DataFrame([extract_features(tweet) for tweet in df['Tweet_content']])
df = pd.concat([df, feature_df], axis=1)

print("Preprocessing completed!")
print(f"Dataset shape: {df.shape}")
print(f"Date range: {df['date'].min()} to {df['date'].max()}")

# Basic statistics
print("\n=== BASIC STATISTICS ===")
print(f"Total tweets: {len(df)}")
print(f"Unique entities: {df['entity'].nunique()}")
print(f"Unique dates: {df['date'].nunique()}")

print("\nSentiment Distribution:")
sentiment_counts = df['sentiment'].value_counts()
for sentiment, count in sentiment_counts.items():
    percentage = (count / len(df)) * 100
    print(f"  {sentiment}: {count} ({percentage:.1f}%)")

print("\nTop 5 Entities by Volume:")
entity_counts = df['entity'].value_counts().head()
for entity, count in entity_counts.items():
    print(f"  {entity}: {count} tweets")

# Entity-wise sentiment analysis
print("\n=== ENTITY-WISE SENTIMENT ANALYSIS ===")
entity_sentiment = pd.crosstab(df['entity'], df['sentiment'])
print("\nSentiment breakdown by entity:")
for entity in entity_sentiment.index:
    pos = entity_sentiment.loc[entity, 'Positive']
    neg = entity_sentiment.loc[entity, 'Negative'] 
    neu = entity_sentiment.loc[entity, 'Neutral']
    total = pos + neg + neu
    
    pos_pct = (pos / total) * 100
    neg_pct = (neg / total) * 100 
    neu_pct = (neu / total) * 100
    
    print(f"  {entity}: Pos {pos_pct:.1f}%, Neg {neg_pct:.1f}%, Neu {neu_pct:.1f}%")

# Daily sentiment trends
print("\n=== DAILY SENTIMENT TRENDS ===")
daily_sentiment = df.groupby(['date', 'sentiment']).size().unstack(fill_value=0)
print("Daily sentiment counts (last 5 days):")
print(daily_sentiment.tail())

# Text analysis
print("\n=== TEXT ANALYSIS ===")
print("Average text statistics by sentiment:")
text_stats = df.groupby('sentiment')[['length', 'word_count', 'exclamation_count']].mean()
print(text_stats.round(2))

# Most common words by sentiment
print("\nMost common words by sentiment:")
for sentiment in ['Positive', 'Negative', 'Neutral']:
    sentiment_tweets = df[df['sentiment'] == sentiment]['cleaned_tweet']
    all_words = ' '.join(sentiment_tweets).split()
    word_freq = Counter(all_words)
    top_words = word_freq.most_common(5)
    print(f"  {sentiment}: {', '.join([word for word, count in top_words])}")

# Save processed data
df.to_csv('processed_sentiment_data.csv', index=False)
print(f"\nProcessed data saved as 'processed_sentiment_data.csv'")

# Create summary report
summary_report = {
    "dataset_overview": {
        "total_tweets": len(df),
        "unique_entities": df['entity'].nunique(),
        "date_range": f"{df['date'].min()} to {df['date'].max()}",
        "sentiment_distribution": sentiment_counts.to_dict()
    },
    "entity_analysis": entity_counts.to_dict(),
    "daily_trends": daily_sentiment.to_dict(),
    "text_statistics": text_stats.to_dict()
}

import json
with open('sentiment_analysis_report.json', 'w') as f:
    json.dump(summary_report, f, indent=2, default=str)

print("Summary report saved as 'sentiment_analysis_report.json'")
print("\n=== ANALYSIS COMPLETE ===")