# Build and train Decision Tree Classifier
print("=== BUILDING DECISION TREE CLASSIFIER ===")

# Create multiple decision tree models with different configurations
models = {}

# 1. Basic Decision Tree (no restrictions)
print("\n1. Training Basic Decision Tree...")
dt_basic = DecisionTreeClassifier(random_state=42)
dt_basic.fit(X_train, y_train)
models['Basic'] = dt_basic

# 2. Decision Tree with max_depth restriction
print("2. Training Decision Tree with max_depth=10...")
dt_depth = DecisionTreeClassifier(max_depth=10, random_state=42)
dt_depth.fit(X_train, y_train)
models['Max Depth 10'] = dt_depth

# 3. Decision Tree with min_samples_split restriction
print("3. Training Decision Tree with min_samples_split=100...")
dt_samples = DecisionTreeClassifier(min_samples_split=100, random_state=42)
dt_samples.fit(X_train, y_train)
models['Min Samples 100'] = dt_samples

# 4. Optimized Decision Tree with multiple parameters
print("4. Training Optimized Decision Tree...")
dt_optimized = DecisionTreeClassifier(
    max_depth=8,
    min_samples_split=50,
    min_samples_leaf=20,
    max_features='sqrt',
    random_state=42
)
dt_optimized.fit(X_train, y_train)
models['Optimized'] = dt_optimized

# 5. Decision Tree with entropy criterion
print("5. Training Decision Tree with entropy criterion...")
dt_entropy = DecisionTreeClassifier(
    criterion='entropy',
    max_depth=10,
    min_samples_split=50,
    random_state=42
)
dt_entropy.fit(X_train, y_train)
models['Entropy'] = dt_entropy

print(f"\nTrained {len(models)} different decision tree models!")

# Evaluate all models
print("\n=== MODEL EVALUATION ===")
results = {}

for name, model in models.items():
    # Make predictions
    y_pred_train = model.predict(X_train)
    y_pred_test = model.predict(X_test)
    
    # Calculate accuracies
    train_accuracy = accuracy_score(y_train, y_pred_train)
    test_accuracy = accuracy_score(y_test, y_pred_test)
    
    # Store results
    results[name] = {
        'train_accuracy': train_accuracy,
        'test_accuracy': test_accuracy,
        'overfitting': train_accuracy - test_accuracy
    }
    
    print(f"\n{name} Decision Tree:")
    print(f"  Training Accuracy: {train_accuracy:.4f}")
    print(f"  Testing Accuracy:  {test_accuracy:.4f}")
    print(f"  Overfitting Gap:   {train_accuracy - test_accuracy:.4f}")

# Find the best model
best_model_name = max(results.keys(), key=lambda x: results[x]['test_accuracy'])
best_model = models[best_model_name]
print(f"\n🏆 Best Model: {best_model_name}")
print(f"   Test Accuracy: {results[best_model_name]['test_accuracy']:.4f}")

# Save results for comparison
results_df = pd.DataFrame(results).T
print(f"\n=== RESULTS SUMMARY ===")
print(results_df.round(4))