import plotly.graph_objects as go

# Target distribution data
target_data = {"no": 36537, "yes": 4639}

# Calculate percentages
total = sum(target_data.values())
percentages = {k: (v/total)*100 for k, v in target_data.items()}

# Create bar chart
fig = go.Figure()

# Add bars with cliponaxis=False for the trace
fig.add_trace(go.Bar(
    x=list(target_data.keys()),
    y=list(target_data.values()),
    text=[f'{v:,}<br>({percentages[k]:.1f}%)' for k, v in target_data.items()],
    textposition='auto',
    marker_color=['#1FB8CD', '#FFC185'],
    cliponaxis=False
))

# Update layout
fig.update_layout(
    title='Target Distribution',
    xaxis_title='Subscribe',
    yaxis_title='Count',
    showlegend=False
)

# Save the chart
fig.write_image('bank_marketing_target_distribution.png')