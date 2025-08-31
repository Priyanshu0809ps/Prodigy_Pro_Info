# Prepare features and target for machine learning
print("=== PREPARING DATA FOR MACHINE LEARNING ===")

# Separate features and target
X = df_processed.drop('y', axis=1)
y = df_processed['y']

print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")
print(f"Feature names: {list(X.columns)}")

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining set: {X_train.shape}, {y_train.shape}")
print(f"Testing set: {X_test.shape}, {y_test.shape}")

# Check target distribution in train and test sets
print(f"\nTraining set target distribution:")
print(y_train.value_counts(normalize=True))
print(f"\nTesting set target distribution:")
print(y_test.value_counts(normalize=True))

# Feature importance analysis using correlation
feature_importance = abs(correlations.drop('y')).sort_values(ascending=False)
print(f"\nTop 10 most important features by correlation:")
print(feature_importance.head(10))

# Create feature importance DataFrame for later use
feature_names = X.columns.tolist()
print(f"\nTotal features for decision tree: {len(feature_names)}")
print(f"Sample features: {feature_names[:10]}")