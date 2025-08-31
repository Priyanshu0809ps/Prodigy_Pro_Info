import plotly.graph_objects as go
import plotly.io as pio

# Data from the provided JSON
data = {
    "feature_importance": [
        {"feature": "duration", "importance": 0.473651, "description": "Call Duration"},
        {"feature": "nr.employed", "importance": 0.254253, "description": "Number of Employees"},
        {"feature": "euribor3m", "importance": 0.070991, "description": "Euribor 3 Month Rate"},
        {"feature": "cons.conf.idx", "importance": 0.068784, "description": "Consumer Confidence Index"},
        {"feature": "age", "importance": 0.025225, "description": "Age"},
        {"feature": "emp.var.rate", "importance": 0.024190, "description": "Employment Variation Rate"},
        {"feature": "pdays", "importance": 0.022440, "description": "Days Since Last Contact"},
        {"feature": "day_of_week", "importance": 0.011475, "description": "Contact Day of Week"},
        {"feature": "cons.price.idx", "importance": 0.011204, "description": "Consumer Price Index"},
        {"feature": "education", "importance": 0.007162, "description": "Education Level"}
    ]
}

# Extract data and truncate descriptions to 15 characters
features = []
importances = []
descriptions = []

for item in data["feature_importance"]:
    features.append(item["feature"])
    importances.append(item["importance"])
    # Truncate descriptions to 15 characters
    desc = item["description"]
    if len(desc) > 15:
        if desc == "Number of Employees":
            desc = "Num Employees"
        elif desc == "Euribor 3 Month Rate":
            desc = "Euribor 3M Rate"
        elif desc == "Consumer Confidence Index":
            desc = "Consumer Conf"
        elif desc == "Employment Variation Rate":
            desc = "Emp Var Rate"
        elif desc == "Days Since Last Contact":
            desc = "Days Since Last"
        elif desc == "Contact Day of Week":
            desc = "Contact Day"
        elif desc == "Consumer Price Index":
            desc = "Consumer Price"
        elif desc == "Education Level":
            desc = "Education"
    descriptions.append(desc)

# Reverse order so highest importance appears at top
features.reverse()
importances.reverse()
descriptions.reverse()

# Create horizontal bar chart
fig = go.Figure()

fig.add_trace(go.Bar(
    x=importances,
    y=descriptions,
    orientation='h',
    marker_color='#1FB8CD',
    text=[f'{imp:.3f}' for imp in importances],
    textposition='inside',
    textfont=dict(color='white', size=12),
    cliponaxis=False
))

# Update layout
fig.update_layout(
    title='Decision Tree Feature Importance',
    xaxis_title='Importance Score',
    yaxis_title='Feature',
    xaxis=dict(range=[0, 0.5]),
    showlegend=False
)

# Save the chart
fig.write_image('feature_importance_chart.png')