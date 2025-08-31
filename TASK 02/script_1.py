# Basic dataset information
print("Dataset Info:")
print(df.info())
print("\n" + "="*50)

# Check for missing values
print("Missing Values:")
missing_values = df.isnull().sum()
print(missing_values)
print("\nMissing Values Percentage:")
missing_percent = (missing_values / len(df)) * 100
print(missing_percent)
print("\n" + "="*50)

# Basic statistics
print("Dataset Statistics:")
print(df.describe())
print("\n" + "="*50)

# Data types
print("Data Types:")
print(df.dtypes)