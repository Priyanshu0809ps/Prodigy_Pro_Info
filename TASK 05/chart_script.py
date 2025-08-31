import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Load the data
df = pd.read_csv('sample_us_accidents.csv')

# Count accidents by hour of day
hourly_counts = df.groupby('Hour').size().reset_index(name='Count')

# Create bar chart showing accident count by hour of day
fig = px.bar(hourly_counts, 
             x='Hour', 
             y='Count',
             title="Traffic Accident Patterns by Hour",
             color_discrete_sequence=['#1FB8CD'])

fig.update_layout(
    xaxis_title="Hour of Day",
    yaxis_title="Accident Count"
)

# Format y-axis to show abbreviated numbers
fig.update_yaxes(tickformat='.0s')

# Save the chart
fig.write_image("traffic_accidents_by_hour.png")