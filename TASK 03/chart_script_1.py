import plotly.graph_objects as go

# Data for model performance
model_names = ["Basic", "Max Depth 10", "Min Samples 100", "Optimized", "Entropy"]
accuracies = [0.8904, 0.9104, 0.9129, 0.9074, 0.9132]

# Convert to percentages
accuracies_pct = [acc * 100 for acc in accuracies]

# Define colors - highlight the best model (Entropy) with a different color
colors = ['#5D878F', '#5D878F', '#5D878F', '#5D878F', '#1FB8CD']

# Create bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    x=model_names,
    y=accuracies_pct,
    marker_color=colors,
    text=[f'{acc:.1f}%' for acc in accuracies_pct],
    textposition='outside',
    cliponaxis=False
))

# Update layout
fig.update_layout(
    title='Decision Tree Model Performance',
    xaxis_title='Model Type',
    yaxis_title='Accuracy (%)',
    showlegend=False
)

# Update axes - remove tickangle to keep labels horizontal, add grid
fig.update_xaxes()
fig.update_yaxes(range=[85, 95], showgrid=True, gridwidth=1, gridcolor='lightgray')

# Save the chart
fig.write_image('model_performance_comparison.png')