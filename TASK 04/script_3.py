# Fix the JSON serialization and complete the analysis
import pandas as pd
import numpy as np
import json
from collections import Counter

# Load the processed data
df = pd.read_csv('processed_sentiment_data.csv')
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['date'] = df['timestamp'].dt.date

print("=== SENTIMENT ANALYSIS PROJECT SUMMARY ===\n")

# Basic statistics
print("1. DATASET OVERVIEW")
print(f"   Total tweets analyzed: {len(df):,}")
print(f"   Unique entities: {df['entity'].nunique()}")
print(f"   Date range: {df['date'].min()} to {df['date'].max()}")
print(f"   Analysis period: {(df['date'].max() - df['date'].min()).days} days")

# Sentiment distribution
print("\n2. OVERALL SENTIMENT DISTRIBUTION")
sentiment_counts = df['sentiment'].value_counts()
for sentiment, count in sentiment_counts.items():
    percentage = (count / len(df)) * 100
    print(f"   {sentiment}: {count:,} tweets ({percentage:.1f}%)")

# Entity analysis
print("\n3. ENTITY PERFORMANCE RANKING")
entity_counts = df['entity'].value_counts()
print("   Top entities by mention volume:")
for i, (entity, count) in enumerate(entity_counts.head(10).items(), 1):
    print(f"   {i:2d}. {entity}: {count} mentions")

# Entity sentiment breakdown
print("\n4. ENTITY SENTIMENT ANALYSIS")
entity_sentiment = pd.crosstab(df['entity'], df['sentiment'], normalize='index') * 100
print("   Sentiment breakdown by entity (%):")
print("   Entity        Positive  Negative  Neutral")
print("   " + "-" * 40)
for entity in entity_sentiment.index:
    pos = entity_sentiment.loc[entity, 'Positive']
    neg = entity_sentiment.loc[entity, 'Negative']
    neu = entity_sentiment.loc[entity, 'Neutral']
    print(f"   {entity:<12} {pos:8.1f}  {neg:8.1f}  {neu:7.1f}")

# Most positive and negative entities
print("\n5. SENTIMENT LEADERS")
entity_pos_pct = entity_sentiment['Positive'].sort_values(ascending=False)
entity_neg_pct = entity_sentiment['Negative'].sort_values(ascending=False)

print("   Most positive entities:")
for i, (entity, pct) in enumerate(entity_pos_pct.head(3).items(), 1):
    print(f"   {i}. {entity}: {pct:.1f}% positive")

print("   Most negative entities:")
for i, (entity, pct) in enumerate(entity_neg_pct.head(3).items(), 1):
    print(f"   {i}. {entity}: {pct:.1f}% negative")

# Daily trends (last 7 days)
print("\n6. RECENT SENTIMENT TRENDS (Last 7 Days)")
recent_dates = sorted(df['date'].unique())[-7:]
daily_sentiment = df[df['date'].isin(recent_dates)].groupby(['date', 'sentiment']).size().unstack(fill_value=0)

print("   Date       Positive  Negative  Neutral  Total")
print("   " + "-" * 45)
for date in recent_dates:
    if date in daily_sentiment.index:
        pos = daily_sentiment.loc[date, 'Positive']
        neg = daily_sentiment.loc[date, 'Negative'] 
        neu = daily_sentiment.loc[date, 'Neutral']
        total = pos + neg + neu
        print(f"   {date}  {pos:8d}  {neg:8d}  {neu:7d}  {total:5d}")

# Text characteristics
print("\n7. TEXT ANALYSIS INSIGHTS")
text_stats = df.groupby('sentiment')[['length', 'word_count', 'exclamation_count', 'question_count']].mean()
print("   Average text characteristics by sentiment:")
print("   Sentiment  Length  Words  Exclamations  Questions")
print("   " + "-" * 47)
for sentiment in text_stats.index:
    length = text_stats.loc[sentiment, 'length']
    words = text_stats.loc[sentiment, 'word_count']
    excl = text_stats.loc[sentiment, 'exclamation_count']
    quest = text_stats.loc[sentiment, 'question_count']
    print(f"   {sentiment:<9} {length:6.1f}  {words:5.1f}  {excl:12.1f}  {quest:9.1f}")

# Key insights
print("\n8. KEY INSIGHTS")
total_positive = sentiment_counts.get('Positive', 0)
total_negative = sentiment_counts.get('Negative', 0)
total_neutral = sentiment_counts.get('Neutral', 0)

print(f"   • Overall sentiment is fairly balanced across all categories")
print(f"   • {entity_counts.index[0]} has the highest mention volume ({entity_counts.iloc[0]} tweets)")
print(f"   • {entity_pos_pct.index[0]} shows the most positive sentiment ({entity_pos_pct.iloc[0]:.1f}%)")
print(f"   • {entity_neg_pct.index[0]} shows the most negative sentiment ({entity_neg_pct.iloc[0]:.1f}%)")

if total_positive > total_negative:
    print(f"   • Positive sentiment slightly outweighs negative ({total_positive} vs {total_negative})")
elif total_negative > total_positive:
    print(f"   • Negative sentiment slightly outweighs positive ({total_negative} vs {total_positive})")
else:
    print(f"   • Positive and negative sentiments are perfectly balanced")

# Recommendations
print("\n9. STRATEGIC RECOMMENDATIONS")
print("   For Brand Management:")
print("   • Monitor entities with high negative sentiment for reputation risks")
print("   • Leverage positive sentiment leaders for partnership opportunities")
print("   • Track daily sentiment trends for early crisis detection")
print("   • Focus engagement efforts on high-volume entities")

print("\n   For Product Development:")
print("   • Analyze negative feedback patterns for improvement opportunities")
print("   • Study positive sentiment drivers for feature enhancement")
print("   • Use entity-specific insights for targeted product positioning")

print("\n=== END OF ANALYSIS ===")

# Save clean summary data
summary_data = {
    'total_tweets': int(len(df)),
    'sentiment_distribution': {k: int(v) for k, v in sentiment_counts.items()},
    'top_entities': {k: int(v) for k, v in entity_counts.head(5).items()},
    'entity_sentiment_percentages': {
        entity: {
            'positive': float(entity_sentiment.loc[entity, 'Positive']),
            'negative': float(entity_sentiment.loc[entity, 'Negative']),
            'neutral': float(entity_sentiment.loc[entity, 'Neutral'])
        } for entity in entity_sentiment.index
    }
}

with open('clean_sentiment_summary.json', 'w') as f:
    json.dump(summary_data, f, indent=2)

print("\nClean summary saved as 'clean_sentiment_summary.json'")