# Try to access World Bank population data using requests and pandas
import requests
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# First, let's try to get the data using the World Bank API
print("Fetching World Bank population data...")

# Get population data for all countries, latest available year
# Using the API URL with JSON format
url = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&per_page=500&date=2022"

try:
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for bad status codes
    
    # The World Bank API returns JSON data
    json_data = response.json()
    
    print(f"API Response status: {response.status_code}")
    print(f"Number of elements in response: {len(json_data)}")
    
    # The first element is metadata, the second is the data
    if len(json_data) > 1:
        data = json_data[1]  # Actual data is in the second element
        
        # Convert to DataFrame
        df = pd.DataFrame(data)
        print(f"DataFrame shape: {df.shape}")
        print(f"DataFrame columns: {df.columns.tolist()}")
        
        # Display first few rows
        print("\nFirst 5 rows of the dataset:")
        print(df.head())
        
        # Check for non-null values
        print(f"\nNumber of non-null population values: {df['value'].notna().sum()}")
        print(f"Number of null population values: {df['value'].isna().sum()}")
        
    else:
        print("Unexpected API response format")
        
except Exception as e:
    print(f"Error fetching data: {e}")