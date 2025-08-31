# Create summary statistics for the cleaned dataset
print("EXPLORATORY DATA ANALYSIS")
print("="*50)

# Basic survival analysis
print("1. SURVIVAL ANALYSIS:")
print(f"Total passengers: {len(df_clean)}")
print(f"Survivors: {df_clean['Survived'].sum()}")
print(f"Deaths: {len(df_clean) - df_clean['Survived'].sum()}")
print(f"Survival rate: {df_clean['Survived'].mean():.2%}")

# Survival by key variables
print("\n2. SURVIVAL BY KEY VARIABLES:")

# By Sex
print("\nSurvival by Sex:")
survival_by_sex = df_clean.groupby('Sex')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_sex.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_sex['Survival_Rate'] = survival_by_sex['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_sex)

# By Passenger Class
print("\nSurvival by Passenger Class:")
survival_by_class = df_clean.groupby('Pclass')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_class.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_class['Survival_Rate'] = survival_by_class['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_class)

# By Age Group
print("\nSurvival by Age Group:")
survival_by_age = df_clean.groupby('AgeGroup')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_age.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_age['Survival_Rate'] = survival_by_age['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_age)

# By Embarked
print("\nSurvival by Embarked:")
survival_by_embarked = df_clean.groupby('Embarked')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_embarked.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_embarked['Survival_Rate'] = survival_by_embarked['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_embarked)

# By Title
print("\nSurvival by Title:")
survival_by_title = df_clean.groupby('Title')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_title.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_title['Survival_Rate'] = survival_by_title['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_title)

# By Family Size
print("\nSurvival by Family Size:")
survival_by_family = df_clean.groupby('FamilySize')['Survived'].agg(['count', 'sum', 'mean'])
survival_by_family.columns = ['Total', 'Survived', 'Survival_Rate']
survival_by_family['Survival_Rate'] = survival_by_family['Survival_Rate'].apply(lambda x: f"{x:.2%}")
print(survival_by_family)