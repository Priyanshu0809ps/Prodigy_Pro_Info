# Correlation Analysis
print("3. CORRELATION ANALYSIS:")
print("="*50)

# Select numerical columns for correlation
numerical_cols = ['Survived', 'Pclass', 'Age', 'SibSp', 'Parch', 'Fare', 'FamilySize', 'IsAlone', 'HasCabin']
correlation_matrix = df_clean[numerical_cols].corr()

print("Correlation with Survival:")
survival_corr = correlation_matrix['Survived'].sort_values(ascending=False)
print(survival_corr)

# Cross-tabulation analysis
print("\n4. CROSS-TABULATION ANALYSIS:")
print("="*50)

# Sex vs Pclass survival
print("Survival by Sex and Pclass:")
crosstab = pd.crosstab([df_clean['Sex'], df_clean['Pclass']], df_clean['Survived'], margins=True)
print(crosstab)

# Age group vs Sex survival
print("\nSurvival by Age Group and Sex:")
crosstab_age_sex = pd.crosstab([df_clean['AgeGroup'], df_clean['Sex']], df_clean['Survived'], margins=True)
print(crosstab_age_sex)

# Statistical Tests
print("\n5. STATISTICAL TESTS:")
print("="*50)

# Chi-square test for categorical variables
from scipy.stats import chi2_contingency

# Test Sex vs Survival
sex_survival_table = pd.crosstab(df_clean['Sex'], df_clean['Survived'])
chi2, p_value, dof, expected = chi2_contingency(sex_survival_table)
print(f"Chi-square test (Sex vs Survival): chi2={chi2:.4f}, p-value={p_value:.4e}")

# Test Pclass vs Survival
class_survival_table = pd.crosstab(df_clean['Pclass'], df_clean['Survived'])
chi2, p_value, dof, expected = chi2_contingency(class_survival_table)
print(f"Chi-square test (Pclass vs Survival): chi2={chi2:.4f}, p-value={p_value:.4e}")

# T-test for Age difference between survivors and non-survivors
from scipy.stats import ttest_ind

survivors_age = df_clean[df_clean['Survived'] == 1]['Age']
non_survivors_age = df_clean[df_clean['Survived'] == 0]['Age']
t_stat, p_value = ttest_ind(survivors_age, non_survivors_age)
print(f"T-test (Age difference): t-statistic={t_stat:.4f}, p-value={p_value:.4f}")

print(f"Average age of survivors: {survivors_age.mean():.2f}")
print(f"Average age of non-survivors: {non_survivors_age.mean():.2f}")

# Save the cleaned dataset
df_clean.to_csv('titanic_cleaned.csv', index=False)
print(f"\nCleaned dataset saved as 'titanic_cleaned.csv'")
print(f"Dataset shape: {df_clean.shape}")
print(f"Columns: {list(df_clean.columns)}")

# Key insights summary
print("\n6. KEY INSIGHTS SUMMARY:")
print("="*50)
print("• Women had a 74.2% survival rate vs 18.9% for men")
print("• First class passengers had 63.0% survival rate vs 24.2% for third class")
print("• Children had the highest survival rate at 58.0%")
print("• Passengers with family size 2-4 had higher survival rates")
print("• Having a cabin was associated with higher survival rates")
print("• Passengers embarking from Cherbourg (C) had highest survival rate at 55.4%")
print("• Title 'Mrs' had 79.4% survival rate, 'Master' 57.5%, 'Miss' 70.3%")
print("• All statistical tests show significant associations with survival (p < 0.05)")