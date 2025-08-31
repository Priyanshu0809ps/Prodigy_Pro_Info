import pandas as pd
import plotly.graph_objects as go

# Load the Titanic dataset
df = pd.read_csv('titanic_cleaned.csv')

# Calculate survival rates by passenger class
survival_by_class = df.groupby('Pclass')['Survived'].agg(['sum', 'count']).reset_index()
survival_by_class['survival_rate'] = (survival_by_class['sum'] / survival_by_class['count']) * 100

# Create class labels with character limit
class_labels = {1: '1st', 2: '2nd', 3: '3rd'}
survival_by_class['Class'] = survival_by_class['Pclass'].map(class_labels)

# Create bar chart
fig = go.Figure()

# Add bars with brand colors
colors = ['#1FB8CD', '#FFC185', '#ECEBD5']
fig.add_trace(go.Bar(
    x=survival_by_class['Class'],
    y=survival_by_class['survival_rate'],
    marker_color=colors[:len(survival_by_class)],
    text=[f"{rate:.1f}%" for rate in survival_by_class['survival_rate']],
    textposition='outside',
    showlegend=False
))

# Update layout
fig.update_layout(
    title='Titanic Survival by Class',
    xaxis_title='Class',
    yaxis_title='Survival Rate (%)'
)

# Save the chart
fig.write_image('titanic_survival_by_class.png')
print("Chart saved as titanic_survival_by_class.png")