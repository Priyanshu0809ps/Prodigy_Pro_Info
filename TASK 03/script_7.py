# Detailed analysis of the best model
print("=== DETAILED ANALYSIS OF BEST MODEL ===")
print(f"Best Model: {best_model_name} Decision Tree")

# Get predictions from the best model
y_pred_train_best = best_model.predict(X_train)
y_pred_test_best = best_model.predict(X_test)

# Detailed classification report
print(f"\n=== CLASSIFICATION REPORT (TEST SET) ===")
class_report = classification_report(y_test, y_pred_test_best, 
                                   target_names=['No Subscription', 'Subscription'],
                                   output_dict=True)
print(classification_report(y_test, y_pred_test_best, 
                          target_names=['No Subscription', 'Subscription']))

# Confusion Matrix
print(f"\n=== CONFUSION MATRIX ===")
cm = confusion_matrix(y_test, y_pred_test_best)
print("Confusion Matrix:")
print(f"                  Predicted")
print(f"Actual    No   Yes")
print(f"No      {cm[0,0]:5d} {cm[0,1]:5d}")
print(f"Yes     {cm[1,0]:5d} {cm[1,1]:5d}")

# Calculate additional metrics
tn, fp, fn, tp = cm.ravel()
precision = tp / (tp + fp) if (tp + fp) > 0 else 0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0
f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
specificity = tn / (tn + fp) if (tn + fp) > 0 else 0

print(f"\n=== DETAILED METRICS ===")
print(f"True Positives (TP):  {tp}")
print(f"True Negatives (TN):  {tn}")
print(f"False Positives (FP): {fp}")
print(f"False Negatives (FN): {fn}")
print(f"")
print(f"Precision:    {precision:.4f}")
print(f"Recall:       {recall:.4f}")
print(f"F1-Score:     {f1_score:.4f}")
print(f"Specificity:  {specificity:.4f}")
print(f"Accuracy:     {accuracy_score(y_test, y_pred_test_best):.4f}")

# Feature Importance Analysis
print(f"\n=== FEATURE IMPORTANCE ANALYSIS ===")
feature_importance = best_model.feature_importances_
feature_importance_df = pd.DataFrame({
    'Feature': X.columns,
    'Importance': feature_importance
}).sort_values('Importance', ascending=False)

print("Top 10 Most Important Features:")
print(feature_importance_df.head(10))

# Create a summary of the original feature names for interpretation
original_feature_mapping = {
    'age': 'Age',
    'job': 'Job Type',
    'marital': 'Marital Status',
    'education': 'Education Level',
    'default': 'Credit Default',
    'housing': 'Housing Loan',
    'loan': 'Personal Loan',
    'contact': 'Contact Communication Type',
    'month': 'Contact Month',
    'day_of_week': 'Contact Day of Week',
    'duration': 'Call Duration (seconds)',
    'campaign': 'Number of Contacts (current campaign)',
    'pdays': 'Days since last contact',
    'previous': 'Number of Contacts (previous campaigns)',
    'poutcome': 'Previous Campaign Outcome',
    'emp.var.rate': 'Employment Variation Rate',
    'cons.price.idx': 'Consumer Price Index',
    'cons.conf.idx': 'Consumer Confidence Index',
    'euribor3m': 'Euribor 3 Month Rate',
    'nr.employed': 'Number of Employees'
}

print(f"\n=== TOP 5 FEATURES WITH DESCRIPTIONS ===")
for i, row in feature_importance_df.head(5).iterrows():
    feature_name = row['Feature']
    importance = row['Importance']
    description = original_feature_mapping.get(feature_name, feature_name)
    print(f"{i+1}. {description} ({feature_name}): {importance:.4f}")

# Model tree statistics
print(f"\n=== DECISION TREE STATISTICS ===")
print(f"Tree Depth: {best_model.get_depth()}")
print(f"Number of Leaves: {best_model.get_n_leaves()}")
print(f"Number of Features Used: {(feature_importance > 0).sum()}")
print(f"Total Features Available: {len(feature_importance)}")

# Save important results for visualization
results_summary = {
    'model_name': best_model_name,
    'test_accuracy': results[best_model_name]['test_accuracy'],
    'precision': precision,
    'recall': recall,
    'f1_score': f1_score,
    'confusion_matrix': cm.tolist(),
    'feature_importance': feature_importance_df.head(10).to_dict('records')
}

print(f"\n✅ Decision Tree Analysis Complete!")
print(f"📊 Best Model Accuracy: {results[best_model_name]['test_accuracy']:.2%}")
print(f"🌳 Tree Depth: {best_model.get_depth()}")
print(f"🍃 Number of Leaves: {best_model.get_n_leaves()}")