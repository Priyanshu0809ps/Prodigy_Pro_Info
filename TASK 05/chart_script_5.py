import pandas as pd
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('sample_us_accidents.csv')

# Count accidents by state and get top 10
state_counts = df['State'].value_counts().head(10)

# Reverse the order so highest count is at top
state_counts_reversed = state_counts[::-1]

# Create horizontal bar chart with blue color scheme
fig = go.Figure(go.Bar(
    x=state_counts_reversed.values,
    y=state_counts_reversed.index,
    orientation='h',
    marker=dict(
        color=state_counts_reversed.values,
        colorscale='Blues',
        reversescale=False  # Darker blue for higher values
    )
))

# Update layout
fig.update_layout(
    title="Top 10 States by Traffic Accident Count",
    xaxis_title="Accident Count",
    yaxis_title="State"
)

# Add text labels on bars with exact counts
fig.update_traces(
    text=state_counts_reversed.values,
    textposition='outside',
    cliponaxis=False
)

# Save the chart
fig.write_image('top_10_states_accidents.png')