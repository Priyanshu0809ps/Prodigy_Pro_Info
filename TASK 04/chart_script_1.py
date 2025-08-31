import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('sample_twitter_sentiment_data.csv')

# Group by entity and sentiment to get counts
sentiment_counts = df.groupby(['entity', 'sentiment']).size().reset_index(name='count')

# Create a pivot table for better visualization
pivot_df = sentiment_counts.pivot(index='entity', columns='sentiment', values='count').fillna(0)

# Define colors - using professional colors as requested
color_map = {
    'Positive': '#28A745',  # Green
    'Negative': '#DC3545',  # Red  
    'Neutral': '#6C757D'    # Gray
}

# Create stacked bar chart
fig = go.Figure()

# Add bars for each sentiment
for sentiment in ['Positive', 'Negative', 'Neutral']:
    if sentiment in pivot_df.columns:
        fig.add_trace(go.Bar(
            name=sentiment,
            x=pivot_df.index,
            y=pivot_df[sentiment],
            marker_color=color_map[sentiment],
            hovertemplate='<b>%{x}</b><br>' + 
                         sentiment + ': %{y}<br>' +
                         '<extra></extra>',
            cliponaxis=False
        ))

# Update layout
fig.update_layout(
    title='Sentiment Analysis by Entity',
    xaxis_title='Entity',
    yaxis_title='Tweet Count',
    barmode='stack',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)

# Save the chart
fig.write_image('sentiment_analysis.png')

print("Chart created successfully!")
print(f"Total tweets analyzed: {len(df)}")
print(f"Entities: {len(pivot_df.index)}")
print(f"Sentiment distribution:")
for sentiment in ['Positive', 'Negative', 'Neutral']:
    if sentiment in pivot_df.columns:
        total = pivot_df[sentiment].sum()
        print(f"  {sentiment}: {total}")