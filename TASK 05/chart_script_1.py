import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the traffic accidents data
df = pd.read_csv('sample_us_accidents.csv')

# Count accidents by hour of day
hourly_counts = df['Hour'].value_counts().sort_index()

# Create a complete range of hours (0-23) to ensure all hours are represented
hours = range(24)
accident_counts = [hourly_counts.get(hour, 0) for hour in hours]

# Create the bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    x=list(hours),
    y=accident_counts,
    marker_color='#1FB8CD',  # Strong cyan (blue-like from brand colors)
    cliponaxis=False
))

# Update layout
fig.update_layout(
    title='Traffic Accidents by Hour of Day',
    xaxis_title='Hour of Day',
    yaxis_title='Accident Count',
    showlegend=False
)

# Update axes with grid lines
fig.update_xaxes(
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray',
    tickmode='linear',
    tick0=0,
    dtick=1
)

fig.update_yaxes(
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray'
)

# Save the chart
fig.write_image('traffic_accidents_hourly.png')

print("Chart created successfully!")
print(f"Total accidents in dataset: {len(df)}")
print(f"Hourly distribution:")
for hour in range(24):
    count = accident_counts[hour]
    print(f"Hour {hour:2d}: {count:4d} accidents")