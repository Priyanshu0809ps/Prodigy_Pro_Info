import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# Create sample Twitter sentiment data for the past 30 days
np.random.seed(42)
dates = []
sentiments = []

# Generate data for past 30 days
for i in range(30):
    date = datetime.now() - timedelta(days=29-i)
    
    # Generate random number of tweets per day (50-200 tweets)
    daily_tweets = np.random.randint(50, 200)
    
    # Generate sentiment distribution (varying by day)
    positive_ratio = np.random.uniform(0.3, 0.6)
    negative_ratio = np.random.uniform(0.15, 0.35)
    neutral_ratio = 1 - positive_ratio - negative_ratio
    
    positive_count = int(daily_tweets * positive_ratio)
    negative_count = int(daily_tweets * negative_ratio)
    neutral_count = daily_tweets - positive_count - negative_count
    
    # Add data points
    for _ in range(positive_count):
        dates.append(date)
        sentiments.append('Positive')
    for _ in range(negative_count):
        dates.append(date)
        sentiments.append('Negative')
    for _ in range(neutral_count):
        dates.append(date)
        sentiments.append('Neutral')

# Create DataFrame
df = pd.DataFrame({
    'timestamp': dates,
    'sentiment': sentiments
})

# Convert timestamp to date for grouping
df['date'] = df['timestamp'].dt.date

# Group by date and sentiment to get daily counts
daily_counts = df.groupby(['date', 'sentiment']).size().reset_index(name='count')

# Pivot to get separate columns for each sentiment
daily_pivot = daily_counts.pivot(index='date', columns='sentiment', values='count').fillna(0)

# Create the line chart
fig = go.Figure()

# Add lines for each sentiment with specific colors
fig.add_trace(go.Scatter(
    x=daily_pivot.index,
    y=daily_pivot['Positive'],
    mode='lines+markers',
    name='Positive',
    line=dict(color='green', width=2),
    marker=dict(size=6),
    hovertemplate='<b>%{fullData.name}</b><br>Date: %{x}<br>Count: %{y}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=daily_pivot.index,
    y=daily_pivot['Negative'],
    mode='lines+markers',
    name='Negative',
    line=dict(color='red', width=2),
    marker=dict(size=6),
    hovertemplate='<b>%{fullData.name}</b><br>Date: %{x}<br>Count: %{y}<extra></extra>'
))

fig.add_trace(go.Scatter(
    x=daily_pivot.index,
    y=daily_pivot['Neutral'],
    mode='lines+markers',
    name='Neutral',
    line=dict(color='gray', width=2),
    marker=dict(size=6),
    hovertemplate='<b>%{fullData.name}</b><br>Date: %{x}<br>Count: %{y}<extra></extra>'
))

# Update layout
fig.update_layout(
    title='Sentiment Trends (Past 30 Days)',
    xaxis_title='Date',
    yaxis_title='Tweet Count',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5),
    hovermode='x unified'
)

# Save the chart
fig.write_image('sentiment_trends_chart.png')

print("Chart created successfully!")
print(f"Data shape: {df.shape}")
print(f"Date range: {daily_pivot.index.min()} to {daily_pivot.index.max()}")