import plotly.graph_objects as go
import plotly.io as pio

# Data for the histogram
data = [
    {"Population_Range": "0-1", "Count": 56},
    {"Population_Range": "1-5", "Count": 35},
    {"Population_Range": "5-10", "Count": 29},
    {"Population_Range": "10-25", "Count": 36},
    {"Population_Range": "25-50", "Count": 26},
    {"Population_Range": "50-100", "Count": 13},
    {"Population_Range": "100-250", "Count": 10},
    {"Population_Range": "250-500", "Count": 1},
    {"Population_Range": "500-1000", "Count": 0},
    {"Population_Range": "1000+", "Count": 2}
]

# Extract data for plotting
population_ranges = [d["Population_Range"] for d in data]
counts = [d["Count"] for d in data]

# Create the histogram
fig = go.Figure(data=[
    go.Bar(
        x=population_ranges,
        y=counts,
        text=counts,
        textposition='outside',
        marker_color='#1FB8CD',
        cliponaxis=False
    )
])

# Update layout with shortened labels to meet character limits
fig.update_layout(
    title="Country Pop Distribution (2022)",
    xaxis_title="Pop Range (M)",
    yaxis_title="# Countries",
    showlegend=False
)

# Save the chart
fig.write_image("country_population_histogram.png")