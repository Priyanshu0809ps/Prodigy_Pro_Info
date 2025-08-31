# Data Preprocessing for Decision Tree
print("=== DATA PREPROCESSING FOR DECISION TREE ===")

# Create a copy of the cleaned dataset for processing
df_processed = df_clean.copy()

# Encode categorical variables
print("\n1. Encoding categorical variables...")

# Initialize label encoders dictionary
label_encoders = {}

# List of categorical columns (excluding target)
categorical_features = ['job', 'marital', 'education', 'default', 'housing', 'loan', 
                       'contact', 'month', 'day_of_week', 'poutcome']

# Apply label encoding to categorical features
for feature in categorical_features:
    le = LabelEncoder()
    df_processed[feature] = le.fit_transform(df_processed[feature])
    label_encoders[feature] = le
    print(f"  - {feature}: {len(le.classes_)} unique values")

# Encode target variable
print("\n2. Encoding target variable...")
target_encoder = LabelEncoder()
df_processed['y'] = target_encoder.fit_transform(df_processed['y'])
print(f"  - Target mapping: {dict(zip(target_encoder.classes_, target_encoder.transform(target_encoder.classes_)))}")

# Check the processed dataset
print(f"\n3. Processed dataset shape: {df_processed.shape}")
print(f"   Data types after encoding:")
print(df_processed.dtypes)

# Display first few rows of processed data
print(f"\n4. First 5 rows of processed data:")
print(df_processed.head())

# Feature correlation analysis
print(f"\n5. Feature correlation with target:")
correlations = df_processed.corr()['y'].sort_values(ascending=False)
print(correlations)