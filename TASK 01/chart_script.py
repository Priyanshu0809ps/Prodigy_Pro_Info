import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Data provided
data = [
    {"Country": "India", "Population_Millions": 1425.42},
    {"Country": "China", "Population_Millions": 1412.18},
    {"Country": "Indonesia", "Population_Millions": 278.83},
    {"Country": "Pakistan", "Population_Millions": 243.70},
    {"Country": "Nigeria", "Population_Millions": 223.15},
    {"Country": "Brazil", "Population_Millions": 210.31},
    {"Country": "Bangladesh", "Population_Millions": 169.38},
    {"Country": "Russian Federation", "Population_Millions": 144.24},
    {"Country": "Mexico", "Population_Millions": 128.61},
    {"Country": "Ethiopia", "Population_Millions": 125.38},
    {"Country": "Japan", "Population_Millions": 125.12},
    {"Country": "Philippines", "Population_Millions": 113.96},
    {"Country": "Congo, Dem. Rep.", "Population_Millions": 102.40},
    {"Country": "Viet Nam", "Population_Millions": 99.68},
    {"Country": "Iran, Islamic Rep.", "Population_Millions": 89.52}
]

# Create DataFrame
df = pd.DataFrame(data)

# Abbreviate country names to fit 15 character limit
df['Country'] = df['Country'].replace({
    'Russian Federation': 'Russia',
    'Congo, Dem. Rep.': 'Congo (DRC)',
    'Iran, Islamic Rep.': 'Iran',
    'Viet Nam': 'Vietnam'
})

# Brand colors to cycle through
colors = ['#1FB8CD', '#FFC185', '#ECEBD5', '#5D878F', '#D2BA4C', 
          '#B4413C', '#964325', '#944454', '#13343B', '#DB4545']

# Create color list for all bars
bar_colors = [colors[i % len(colors)] for i in range(len(df))]

# Create horizontal bar chart
fig = go.Figure(data=[
    go.Bar(
        x=df['Population_Millions'],
        y=df['Country'],
        orientation='h',
        marker_color=bar_colors,
        text=[f"{pop:.0f}m" for pop in df['Population_Millions']],
        textposition='inside',
        textfont=dict(color='white', size=12),
        hovertemplate='<b>%{y}</b><br>Population: %{x:.1f}m<extra></extra>'
    )
])

# Update layout
fig.update_layout(
    title='Top 15 Most Populous Countries (2022)',
    xaxis_title='Population (m)',
    yaxis_title='Country',
    uniformtext_minsize=10,
    uniformtext_mode='hide'
)

# Reverse y-axis order to show highest population at top
fig.update_yaxes(categoryorder='total ascending')

# Save the chart
fig.write_image('top_15_populous_countries.png')