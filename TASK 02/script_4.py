# Feature Engineering
print("Feature Engineering...")
print("="*50)

# 1. Extract Title from Name
print("1. Extracting Title from Name:")
df_clean['Title'] = df_clean['Name'].str.extract(' ([A-Za-z]+)\.', expand=False)
print("Title distribution:")
print(df_clean['Title'].value_counts())

# Group rare titles
rare_titles = ['Lady', 'Countess', 'Capt', 'Col', 'Don', 'Dr', 'Major', 'Rev', 'Sir', 'Jonkheer']
df_clean['Title'] = df_clean['Title'].replace(['Mlle', 'Ms'], 'Miss')
df_clean['Title'] = df_clean['Title'].replace('Mme', 'Mrs')
df_clean['Title'] = df_clean['Title'].replace(rare_titles, 'Rare')

print("\nTitle distribution after grouping:")
print(df_clean['Title'].value_counts())

# 2. Create Family Size feature
print("\n2. Creating Family Size feature:")
df_clean['FamilySize'] = df_clean['SibSp'] + df_clean['Parch'] + 1
print(f"Family size distribution:")
print(df_clean['FamilySize'].value_counts().sort_index())

# 3. Create family type categories
print("\n3. Creating IsAlone feature:")
df_clean['IsAlone'] = (df_clean['FamilySize'] == 1).astype(int)
print(f"IsAlone distribution: {df_clean['IsAlone'].value_counts()}")

# 4. Create Age groups
print("\n4. Creating Age groups:")
df_clean['AgeGroup'] = pd.cut(df_clean['Age'], 
                             bins=[0, 12, 18, 35, 60, 80], 
                             labels=['Child', 'Teen', 'Adult', 'Middle', 'Senior'])
print("Age group distribution:")
print(df_clean['AgeGroup'].value_counts())

# 5. Create Fare groups
print("\n5. Creating Fare groups:")
df_clean['FareGroup'] = pd.qcut(df_clean['Fare'], 
                               q=4, 
                               labels=['Low', 'Medium', 'High', 'Very High'])
print("Fare group distribution:")
print(df_clean['FareGroup'].value_counts())

print("\nFeature engineering completed!")
print("="*50)

# Display the cleaned dataset shape and columns
print(f"Final dataset shape: {df_clean.shape}")
print(f"Final columns: {df_clean.columns.tolist()}")
print(f"\nFirst few rows of cleaned data:")
print(df_clean.head())