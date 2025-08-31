# Let's analyze the data patterns first to understand what we have
import pandas as pd
import numpy as np

# Load the generated data
df = pd.read_csv('sample_us_accidents.csv')

print("=== TEMPORAL ANALYSIS ===")
print("\n1. Accidents by Hour of Day:")
hourly_counts = df['Hour'].value_counts().sort_index()
print(hourly_counts)

print("\n2. Accidents by Day of Week:")
daily_counts = df['Day_of_Week'].value_counts()
# Sort by weekday order
weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily_counts = daily_counts.reindex(weekday_order)
print(daily_counts)

print("\n3. Accidents by Month:")
monthly_counts = df['Month'].value_counts().sort_index()
print(monthly_counts)

print("\n4. Average Severity by Hour:")
severity_by_hour = df.groupby('Hour')['Severity'].mean()
print(severity_by_hour)

print("\n5. Weather Impact:")
weather_severity = df.groupby('Weather_Condition')['Severity'].agg(['count', 'mean'])
print(weather_severity)

# Save the processed data for chart creation
import json

# Prepare data for charts
chart_data = {
    "hourly_data": {
        "hours": hourly_counts.index.tolist(),
        "counts": hourly_counts.values.tolist()
    },
    "daily_data": {
        "days": daily_counts.index.tolist(),
        "counts": daily_counts.values.tolist()
    },
    "monthly_data": {
        "months": monthly_counts.index.tolist(),
        "counts": monthly_counts.values.tolist()
    },
    "severity_data": {
        "hours": severity_by_hour.index.tolist(),
        "avg_severity": severity_by_hour.values.tolist()
    }
}

print("\nData prepared for visualization...")
print(f"Hours range: {min(chart_data['hourly_data']['hours'])} to {max(chart_data['hourly_data']['hours'])}")
print(f"Total daily accidents: {sum(chart_data['daily_data']['counts'])}")
print(f"Total monthly accidents: {sum(chart_data['monthly_data']['counts'])}")