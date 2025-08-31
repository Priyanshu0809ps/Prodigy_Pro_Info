# Remove duplicates
df_clean = df.drop_duplicates()
print(f"After removing duplicates: {df_clean.shape}")

# Analyze categorical features
print("\n=== CATEGORICAL FEATURES ANALYSIS ===")
categorical_cols = df_clean.select_dtypes(include=['object']).columns
for col in categorical_cols:
    print(f"\n{col.upper()}:")
    print(df_clean[col].value_counts())
    print(f"Unique values: {df_clean[col].nunique()}")

# Save cleaned dataset summary
print("\n=== CLEANED DATASET SUMMARY ===")
print(f"Shape: {df_clean.shape}")
print(f"Target distribution after cleaning:")
print(df_clean['y'].value_counts())
print(f"Percentage distribution:")
print(df_clean['y'].value_counts(normalize=True) * 100)