import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Create sample traffic accident data based on the US accident dataset structure
print("Creating sample traffic accident dataset...")

# Generate sample data (representative of US accident dataset structure)
n_samples = 10000

# Generate sample accident data
data = {
    'ID': [f'A-{i:06d}' for i in range(1, n_samples + 1)],
    'Source': np.random.choice(['MapQuest', 'Bing'], n_samples, p=[0.7, 0.3]),
    'Severity': np.random.choice([1, 2, 3, 4], n_samples, p=[0.05, 0.8, 0.13, 0.02]),
    'Start_Lat': np.random.uniform(25.0, 49.0, n_samples),  # US latitude range
    'Start_Lng': np.random.uniform(-125.0, -66.0, n_samples),  # US longitude range
    'Distance_mi': np.random.exponential(0.5, n_samples),
    'Temperature_F': np.random.normal(65, 20, n_samples),
    'Humidity_pct': np.random.uniform(20, 100, n_samples),
    'Pressure_in': np.random.normal(29.92, 0.5, n_samples),
    'Visibility_mi': np.random.exponential(8, n_samples),
    'Wind_Speed_mph': np.random.exponential(8, n_samples),
}

# Add categorical variables without probabilities first to avoid errors
states = ['CA', 'TX', 'FL', 'NY', 'PA', 'IL', 'OH', 'GA', 'NC', 'MI']
data['State'] = np.random.choice(states, n_samples)

cities = ['Los Angeles', 'Houston', 'Miami', 'New York', 'Philadelphia', 
          'Chicago', 'Columbus', 'Atlanta', 'Charlotte', 'Detroit']
data['City'] = np.random.choice(cities, n_samples)

weather_conditions = ['Clear', 'Cloudy', 'Rain', 'Snow', 'Fog']
data['Weather_Condition'] = np.random.choice(weather_conditions, n_samples)

data['Sunrise_Sunset'] = np.random.choice(['Day', 'Night'], n_samples)

# Generate start times with realistic patterns (more accidents during rush hours)
start_dates = []
for i in range(n_samples):
    # Random date between 2016-2023
    start_date = datetime(2016, 1, 1) + timedelta(days=random.randint(0, 2555))
    # Simple hour distribution
    hour = random.randint(0, 23)
    minute = random.randint(0, 59)
    start_date = start_date.replace(hour=hour, minute=minute)
    start_dates.append(start_date)

data['Start_Time'] = start_dates

# Create DataFrame
df_accidents = pd.DataFrame(data)

# Add derived columns
df_accidents['Hour'] = pd.to_datetime(df_accidents['Start_Time']).dt.hour
df_accidents['Day_of_Week'] = pd.to_datetime(df_accidents['Start_Time']).dt.day_name()
df_accidents['Month'] = pd.to_datetime(df_accidents['Start_Time']).dt.month
df_accidents['Year'] = pd.to_datetime(df_accidents['Start_Time']).dt.year

# Create road condition based on weather
df_accidents['Road_Condition'] = df_accidents['Weather_Condition'].map({
    'Clear': 'Dry',
    'Cloudy': 'Dry', 
    'Rain': 'Wet',
    'Snow': 'Snow/Ice',
    'Fog': 'Wet'
})

# Adjust some realistic patterns
# Make more accidents during rush hours (6-9 AM, 4-7 PM)
rush_hour_mask = ((df_accidents['Hour'] >= 6) & (df_accidents['Hour'] <= 9)) | \
                 ((df_accidents['Hour'] >= 16) & (df_accidents['Hour'] <= 19))

# Increase probability of higher severity during bad weather
bad_weather_mask = df_accidents['Weather_Condition'].isin(['Rain', 'Snow', 'Fog'])
high_severity_indices = bad_weather_mask.sample(frac=0.3, random_state=42).index
df_accidents.loc[high_severity_indices, 'Severity'] = np.random.choice([3, 4], 
                                                                       size=len(high_severity_indices), 
                                                                       p=[0.7, 0.3])

print(f"Generated {len(df_accidents)} accident records")
print("\nDataset Info:")
print(df_accidents.info())
print("\nFirst 5 rows:")
print(df_accidents.head())

# Basic statistics
print("\n=== BASIC STATISTICS ===")
print(f"Total accidents: {len(df_accidents):,}")
print(f"Date range: {df_accidents['Start_Time'].min()} to {df_accidents['Start_Time'].max()}")
print(f"States covered: {df_accidents['State'].nunique()}")
print(f"Cities covered: {df_accidents['City'].nunique()}")

print("\n=== SEVERITY DISTRIBUTION ===")
severity_counts = df_accidents['Severity'].value_counts().sort_index()
for severity, count in severity_counts.items():
    percentage = (count / len(df_accidents)) * 100
    print(f"Severity {severity}: {count:,} ({percentage:.1f}%)")

print("\n=== WEATHER CONDITIONS ===")
weather_counts = df_accidents['Weather_Condition'].value_counts()
for weather, count in weather_counts.items():
    percentage = (count / len(df_accidents)) * 100
    print(f"{weather}: {count:,} ({percentage:.1f}%)")

print("\n=== ROAD CONDITIONS ===")
road_counts = df_accidents['Road_Condition'].value_counts()
for road, count in road_counts.items():
    percentage = (count / len(df_accidents)) * 100
    print(f"{road}: {count:,} ({percentage:.1f}%)")

print("\n=== TOP 5 STATES BY ACCIDENTS ===")
top_states = df_accidents['State'].value_counts().head()
for state, count in top_states.items():
    percentage = (count / len(df_accidents)) * 100
    print(f"{state}: {count:,} ({percentage:.1f}%)")

# Save to CSV for further analysis
df_accidents.to_csv('sample_us_accidents.csv', index=False)
print("\nDataset saved as 'sample_us_accidents.csv'")