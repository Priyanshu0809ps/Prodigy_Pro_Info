import pandas as pd
import plotly.graph_objects as go
import numpy as np

# Load the Titanic dataset
try:
    df = pd.read_csv('titanic_cleaned.csv')
    print("Dataset loaded successfully")
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")
except FileNotFoundError:
    print("titanic_cleaned.csv not found. Using seaborn's titanic dataset as fallback.")
    import seaborn as sns
    df = sns.load_dataset('titanic')
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {df.columns.tolist()}")

# Check for age column (might be 'Age' or 'age')
age_col = None
for col in df.columns:
    if col.lower() == 'age':
        age_col = col
        break

if age_col is None:
    print("Available columns:", df.columns.tolist())
    raise ValueError("Age column not found in dataset")

# Remove missing values for age
age_data = df[age_col].dropna()
print(f"Age data points: {len(age_data)}")
print(f"Age range: {age_data.min():.1f} to {age_data.max():.1f}")

# Calculate statistics
age_mean = age_data.mean()
age_median = age_data.median()
print(f"Age mean: {age_mean:.1f}, median: {age_median:.1f}")

# Create histogram
fig = go.Figure()

# Add histogram with cliponaxis set on the trace
fig.add_trace(go.Histogram(
    x=age_data,
    nbinsx=30,
    name='Age Distrib',
    marker_color='#1FB8CD',
    opacity=0.7,
    hovertemplate='Age: %{x}<br>Count: %{y}<extra></extra>',
    cliponaxis=False
))

# Add mean line
fig.add_vline(
    x=age_mean,
    line_dash="dash",
    line_color="#B4413C",
    annotation_text=f"Mean: {age_mean:.1f}",
    annotation_position="top right"
)

# Add median line
fig.add_vline(
    x=age_median,
    line_dash="dot",
    line_color="#D2BA4C",
    annotation_text=f"Median: {age_median:.1f}",
    annotation_position="top left"
)

# Update layout
fig.update_layout(
    title="Age Distribution",
    xaxis_title="Age (years)",
    yaxis_title="Count",
    showlegend=False
)

# Update axes
fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')
fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='lightgray')

# Save the chart
fig.write_image("age_distribution.png")
print("Chart saved as age_distribution.png")