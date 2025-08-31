import pandas as pd
import plotly.graph_objects as go

# Load the accidents data
df = pd.read_csv('sample_us_accidents.csv')

# Examine the weather conditions and group them
print("Weather conditions in data:")
print(df['Weather_Condition'].value_counts().head(10))

# Group weather conditions into the 5 main categories
weather_mapping = {
    'Clear': 'Clear',
    'Cloudy': 'Cloudy', 
    'Rain': 'Rain',
    'Snow': 'Snow',
    'Fog': 'Fog'
}

# Map weather conditions to main categories
df['Weather_Cat'] = df['Weather_Condition'].map(weather_mapping)

# Filter out unmapped conditions and count accidents by weather category
df_filtered = df[df['Weather_Cat'].notna()]
weather_counts = df_filtered['Weather_Cat'].value_counts()

print("\nAccident counts by weather category:")
print(weather_counts)

# Create bar chart showing accident counts by weather condition
fig = go.Figure()

# Use warm colors (oranges/reds from brand palette)
warm_colors = ['#FFC185', '#B4413C', '#DB4545', '#964325', '#D2BA4C']

fig.add_trace(go.Bar(
    x=weather_counts.index,
    y=weather_counts.values,
    marker_color=warm_colors[:len(weather_counts)],
    name='Accident Count',
    hovertemplate='<b>%{x}</b><br>Count: %{y}<extra></extra>'
))

fig.update_layout(
    title="Weather Impact on Traffic Accidents",
    xaxis_title="Weather Cond.",
    yaxis_title="Accident Count",
    showlegend=False
)

# Save the chart
fig.write_image('weather_accidents.png')
print("Chart saved successfully!")