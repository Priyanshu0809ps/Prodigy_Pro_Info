import pandas as pd
import plotly.graph_objects as go
import numpy as np

# Load the Titanic dataset
df = pd.read_csv('titanic_cleaned.csv')

# Select the specified numerical variables
variables = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare', 'FamilySize', 'IsAlone', 'HasCabin']

# Filter dataframe to include only the specified variables
df_corr = df[variables].copy()

# Calculate correlation matrix
corr_matrix = df_corr.corr()

# Create the heatmap
fig = go.Figure(data=go.Heatmap(
    z=corr_matrix.values,
    x=corr_matrix.columns,
    y=corr_matrix.columns,
    colorscale='RdBu',
    zmid=0,
    text=np.round(corr_matrix.values, 2),
    texttemplate="%{text}",
    textfont={"size": 10},
    hoverongaps=False,
    showscale=True
))

# Update layout
fig.update_layout(
    title='Titanic Survival Correlations',
    xaxis_title='Variables',
    yaxis_title='Variables'
)

# Update axes
fig.update_xaxes(side="bottom")
fig.update_yaxes(autorange="reversed")

# Save the chart
fig.write_image("titanic_correlation_heatmap.png")