import pandas as pd
import plotly.graph_objects as go

# Load the Titanic dataset
df = pd.read_csv('titanic_cleaned.csv')

# Calculate survival rates by gender
gender_survival = df.groupby('Sex')['Survived'].agg(['count', 'sum']).reset_index()
gender_survival['survival_rate'] = (gender_survival['sum'] / gender_survival['count'] * 100).round(1)

print("Survival rates by gender:")
print(gender_survival[['Sex', 'survival_rate']])

# Create bar chart showing survival rates by gender
fig = go.Figure()

# Add survival rate bars
fig.add_trace(go.Bar(
    x=gender_survival['Sex'],
    y=gender_survival['survival_rate'],
    marker_color=['#1FB8CD', '#FFC185'],
    text=[f'{rate}%' for rate in gender_survival['survival_rate']],
    textposition='auto',
    name='Survival Rate'
))

fig.update_layout(
    title='Titanic Survival by Gender',
    xaxis_title='Gender',
    yaxis_title='Survival Rate (%)'
)

fig.update_yaxes(range=[0, 100])

# Save the chart
fig.write_image('titanic_survival_gender.png')
print("Chart saved as titanic_survival_gender.png")