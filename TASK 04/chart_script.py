import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the sentiment data
try:
    df = pd.read_csv('sample_twitter_sentiment_data.csv')
    print("Data loaded successfully!")
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
except FileNotFoundError:
    print("File not found. Creating sample data for demonstration.")
    # Create sample data for demonstration
    import numpy as np
    np.random.seed(42)
    
    entities = ['Apple', 'Tesla', 'Microsoft', 'Google', 'Amazon', 'Meta', 'Netflix']
    sentiments = ['Positive', 'Negative', 'Neutral']
    
    # Generate sample data
    data = []
    for i in range(1000):
        entity = np.random.choice(entities)
        sentiment = np.random.choice(sentiments, p=[0.45, 0.25, 0.30])  # More positive bias
        data.append({
            'Tweet_ID': f'tweet_{i}',
            'entity': entity,
            'sentiment': sentiment,
            'Tweet_content': f'Sample tweet about {entity}',
            'timestamp': pd.date_range(start='2024-01-01', periods=1000, freq='H')[i]
        })
    
    df = pd.DataFrame(data)

# Calculate sentiment distribution
sentiment_counts = df['sentiment'].value_counts()
sentiment_percentages = (sentiment_counts / len(df) * 100).round(1)

print(f"\nSentiment distribution:")
print(sentiment_counts)

# Create pie chart without hole (full pie instead of donut)
fig = go.Figure(data=[go.Pie(
    labels=sentiment_counts.index,
    values=sentiment_counts.values,
    textinfo='label+percent',
    textposition='inside',
    hovertemplate='<b>%{label}</b><br>' +
                  'Count: %{value}<br>' +
                  'Percentage: %{percent}<br>' +
                  '<extra></extra>',
    marker=dict(colors=['#1FB8CD', '#FFC185', '#ECEBD5'])
)])

fig.update_layout(
    title='Sentiment Distribution',
    uniformtext_minsize=14,
    uniformtext_mode='hide'
)

# Save the chart
fig.write_image('sentiment_pie_chart.png')
print("Chart saved as sentiment_pie_chart.png")