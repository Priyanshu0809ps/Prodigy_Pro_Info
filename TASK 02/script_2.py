# Let's examine the categorical variables
print("Unique values in categorical columns:")
print("\nSex:")
print(df['Sex'].value_counts())
print("\nPclass:")
print(df['Pclass'].value_counts())
print("\nEmbarked:")
print(df['Embarked'].value_counts())
print("\nSurvived:")
print(df['Survived'].value_counts())

# Let's look at the survival rate
print("\nSurvival Rate:")
survival_rate = df['Survived'].mean()
print(f"Overall survival rate: {survival_rate:.2%}")

# Check for duplicates
print(f"\nNumber of duplicate rows: {df.duplicated().sum()}")

# Look at some sample names to understand the structure
print("\nSample Names:")
print(df['Name'].head(10).tolist())