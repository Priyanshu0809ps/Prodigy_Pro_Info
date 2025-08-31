# Data Cleaning Process
print("Starting Data Cleaning Process...")
print("="*50)

# Create a copy for cleaning
df_clean = df.copy()

# 1. Handle Missing Values in Embarked (2 missing values)
print("1. Handling Missing Values in Embarked:")
print(f"Missing values before: {df_clean['Embarked'].isnull().sum()}")
# Fill with mode (most frequent value)
df_clean['Embarked'].fillna(df_clean['Embarked'].mode()[0], inplace=True)
print(f"Missing values after: {df_clean['Embarked'].isnull().sum()}")
print(f"Filled with mode: {df_clean['Embarked'].mode()[0]}")

# 2. Handle Missing Values in Age (177 missing values)
print("\n2. Handling Missing Values in Age:")
print(f"Missing values before: {df_clean['Age'].isnull().sum()}")

# Let's analyze Age distribution by other variables first
print("\nAge statistics by passenger class:")
print(df_clean.groupby('Pclass')['Age'].describe())

# Fill missing ages with median by passenger class
age_median_by_class = df_clean.groupby('Pclass')['Age'].median()
print(f"\nMedian age by class: {age_median_by_class}")

# Fill missing ages based on passenger class
for pclass in [1, 2, 3]:
    mask = (df_clean['Pclass'] == pclass) & (df_clean['Age'].isnull())
    df_clean.loc[mask, 'Age'] = age_median_by_class[pclass]

print(f"Missing values after: {df_clean['Age'].isnull().sum()}")

# 3. Handle Cabin Column (687 missing values - 77%)
print("\n3. Handling Cabin Column:")
print(f"Missing values: {df_clean['Cabin'].isnull().sum()} ({(df_clean['Cabin'].isnull().sum()/len(df_clean)*100):.1f}%)")
print("Creating binary feature 'HasCabin' and dropping original Cabin column")

# Create binary feature for cabin availability
df_clean['HasCabin'] = df_clean['Cabin'].notna().astype(int)
# Drop the original cabin column
df_clean = df_clean.drop('Cabin', axis=1)

print(f"HasCabin distribution: {df_clean['HasCabin'].value_counts()}")
print("\nData cleaning completed!")
print("="*50)

# Check final missing values
print("Final Missing Values Check:")
print(df_clean.isnull().sum())