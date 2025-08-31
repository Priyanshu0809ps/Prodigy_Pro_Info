import plotly.express as px
import pandas as pd

# Create the data
data = [
    {"Category": "Small (1-10M)", "Count": 64, "Percentage": 30.8},
    {"Category": "Medium (10-50M)", "Count": 62, "Percentage": 29.8},
    {"Category": "V.Small (<1M)", "Count": 56, "Percentage": 26.9},
    {"Category": "V.Large (>100M)", "Count": 13, "Percentage": 6.2},
    {"Category": "Large (50-100M)", "Count": 13, "Percentage": 6.2}
]

df = pd.DataFrame(data)

# Define the brand colors
colors = ['#1FB8CD', '#FFC185', '#ECEBD5', '#5D878F', '#D2BA4C']

# Create the pie chart
fig = px.pie(df, 
             values='Count', 
             names='Category',
             title='Countries by Population Size (2022)',
             color_discrete_sequence=colors)

# Update traces to show both count and percentage
fig.update_traces(
    textposition='inside',
    textinfo='label+percent',
    hovertemplate='<b>%{label}</b><br>' +
                  'Count: %{value}<br>' +
                  'Percentage: %{percent}<br>' +
                  '<extra></extra>'
)

# Update layout for pie chart specific requirements
fig.update_layout(
    uniformtext_minsize=14, 
    uniformtext_mode='hide',
    showlegend=True
)

# Save the chart
fig.write_image('population_distribution_pie.png')