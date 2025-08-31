import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Load the traffic accident data
df = pd.read_csv('sample_us_accidents.csv')

print("Data loaded successfully!")
print("Data shape:", df.shape)
print("Severity values:", df['Severity'].value_counts().sort_index())

# Create the scatter plot map
fig = go.Figure()

# Add scatter plot with color and size based on severity
fig.add_trace(go.Scatter(
    x=df['Start_Lng'],
    y=df['Start_Lat'],
    mode='markers',
    marker=dict(
        size=df['Severity'] * 4,  # Size proportional to severity
        color=df['Severity'],
        colorscale=[[0, 'green'], [0.33, 'yellow'], [0.66, 'orange'], [1, 'red']],
        cmin=1,  # Set minimum color scale to 1
        cmax=4,  # Set maximum color scale to 4
        colorbar=dict(
            title="Severity",
            tickmode='array',
            tickvals=[1, 2, 3, 4],
            ticktext=['1', '2', '3', '4']
        ),
        opacity=0.4,  # Increased transparency to reduce overplotting
        line=dict(width=0.3, color='white')
    ),
    hovertemplate='<b>Lat:</b> %{y:.3f}<br><b>Lng:</b> %{x:.3f}<br><b>Severity:</b> %{marker.color}<extra></extra>',
    showlegend=False
))

# Update layout
fig.update_layout(
    title="Traffic Accident Hotspots Across US States",
    xaxis_title="Longitude",
    yaxis_title="Latitude"
)

# Save the chart
fig.write_image('traffic_accident_hotspots.png')
print("Chart saved as traffic_accident_hotspots.png")