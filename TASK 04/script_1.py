# Create a comprehensive sentiment analysis implementation
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from datetime import datetime, timedelta
import random

# Set style for visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Create sample Twitter sentiment data based on the dataset structure
np.random.seed(42)
random.seed(42)

# Sample entities and their typical sentiment patterns
entities = ['Apple', 'Tesla', 'Microsoft', 'Google', 'Amazon', 'Netflix', 'Facebook', 'Twitter', 'OpenAI', 'SpaceX']
sentiments = ['Positive', 'Negative', 'Neutral']

# Sample tweets for different sentiments
positive_tweets = [
    "Love the new {entity} product! Amazing features and great design.",
    "{entity} really outdid themselves this time. Incredible innovation!",
    "Just tried the latest {entity} service and I'm impressed!",
    "{entity} continues to lead the market with excellent products.",
    "Great experience with {entity}. Highly recommend!"
]

negative_tweets = [
    "{entity} really disappointed me with their latest update.",
    "Not happy with {entity}'s customer service today.",
    "{entity} needs to fix their issues immediately.",
    "Terrible experience with {entity}. Won't recommend.",
    "{entity} has gone downhill lately. Very disappointed."
]

neutral_tweets = [
    "{entity} announced their quarterly results today.",
    "Saw {entity} mentioned in the news today.",
    "{entity} is hosting a conference next month.",
    "Update: {entity} stock price changed today.",
    "{entity} released their annual report."
]

# Generate sample dataset
data = []
for i in range(1000):
    entity = random.choice(entities)
    sentiment = random.choice(sentiments)
    
    if sentiment == 'Positive':
        tweet_template = random.choice(positive_tweets)
    elif sentiment == 'Negative':
        tweet_template = random.choice(negative_tweets)
    else:
        tweet_template = random.choice(neutral_tweets)
    
    tweet = tweet_template.format(entity=entity)
    
    # Add some noise to make it more realistic
    if random.random() < 0.1:  # 10% chance to add hashtags
        tweet += f" #{entity.lower()} #tech"
    
    data.append({
        'Tweet_ID': f'tweet_{i+1}',
        'entity': entity,
        'sentiment': sentiment,
        'Tweet_content': tweet,
        'timestamp': datetime.now() - timedelta(days=random.randint(0, 30))
    })

# Create DataFrame
df = pd.DataFrame(data)

# Display basic statistics
print("Dataset Overview:")
print(f"Total tweets: {len(df)}")
print(f"Unique entities: {df['entity'].nunique()}")
print("\nSentiment Distribution:")
print(df['sentiment'].value_counts())
print("\nEntity Distribution:")
print(df['entity'].value_counts())

# Save the dataset
df.to_csv('sample_twitter_sentiment_data.csv', index=False)
print("\nSample dataset saved as 'sample_twitter_sentiment_data.csv'")

df.head()