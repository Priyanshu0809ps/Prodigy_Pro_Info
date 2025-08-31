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
    'State': np.random.choice(['CA', 'TX', 'FL', 'NY', 'PA', 'IL', 'OH', 'GA', 'NC', 'MI'], 
                             n_samples, p=[0.15, 0.12, 0.10, 0.08, 0.08, 0.08, 0.08, 0.07, 0.07, 0.17]),
    'City': np.random.choice(['Los Angeles', 'Houston', 'Miami', 'New York', 'Philadelphia', 
                             'Chicago', 'Columbus', 'Atlanta', 'Charlotte', 'Detroit'], n_samples),
    'Temperature_F': np.random.normal(65, 20, n_samples),
    'Humidity_pct': np.random.uniform(20, 100, n_samples),
    'Pressure_in': np.random.normal(29.92, 0.5, n_samples),
    'Visibility_mi': np.random.exponential(8, n_samples),
    'Wind_Speed_mph': np.random.exponential(8, n_samples),
    'Weather_Condition': np.random.choice(['Clear', 'Cloudy', 'Rain', 'Snow', 'Fog'], 
                                         n_samples, p=[0.5, 0.25, 0.15, 0.05, 0.05]),
    'Sunrise_Sunset': np.random.choice(['Day', 'Night'], n_samples, p=[0.65, 0.35])
}

# Generate start times with realistic patterns (more accidents during rush hours)
start_dates = []
for i in range(n_samples):
    # Random date between 2016-2023
    start_date = datetime(2016, 1, 1) + timedelta(days=random.randint(0, 2555))
    # Adjust hour based on rush hour patterns
    hour_weights = [0.02, 0.01, 0.01, 0.01, 0.02, 0.04, 0.08, 0.12, 0.10, 0.08, 
                   0.07, 0.08, 0.09, 0.10, 0.11, 0.12, 0.14, 0.15, 0.09, 0.06, 
                   0.04, 0.03, 0.02, 0.02]
    hour = np.random.choice(range(24), p=hour_weights)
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
print(df_accidents['Severity'].value_counts().sort_index())

print("\n=== WEATHER CONDITIONS ===")
print(df_accidents['Weather_Condition'].value_counts())

print("\n=== ROAD CONDITIONS ===")
print(df_accidents['Road_Condition'].value_counts())

# Save to CSV for further analysis
df_accidents.to_csv('sample_us_accidents.csv', index=False)
print("\nDataset saved as 'sample_us_accidents.csv'")