# Create a sample prediction demonstration
print("=== CUSTOMER PURCHASE PREDICTION DEMONSTRATION ===")

# Create sample customer profiles for prediction
sample_customers = pd.DataFrame({
    'age': [35, 45, 28, 60, 25],
    'job': [0, 2, 7, 6, 9],  # admin, blue-collar, services, retired, student
    'marital': [1, 1, 0, 1, 0],  # married, married, single, married, single  
    'education': [4, 2, 4, 1, 4],  # university, basic.9y, university, basic.6y, university
    'default': [0, 0, 0, 0, 0],  # no default
    'housing': [2, 2, 1, 2, 1],  # yes, yes, no, yes, no
    'loan': [0, 0, 0, 0, 0],  # no loan
    'contact': [0, 1, 0, 1, 0],  # cellular, telephone, cellular, telephone, cellular
    'month': [4, 6, 2, 9, 4],  # different months
    'day_of_week': [1, 2, 3, 4, 0],  # different days
    'duration': [200, 450, 150, 600, 300],  # call duration in seconds
    'campaign': [1, 2, 1, 1, 3],  # number of contacts
    'pdays': [999, 999, 999, 999, 999],  # not previously contacted
    'previous': [0, 0, 0, 0, 0],  # no previous contacts
    'poutcome': [1, 1, 1, 1, 1],  # nonexistent
    'emp.var.rate': [1.1, 1.1, 1.1, 1.1, 1.1],
    'cons.price.idx': [93.994, 93.994, 93.994, 93.994, 93.994],
    'cons.conf.idx': [-36.4, -36.4, -36.4, -36.4, -36.4],
    'euribor3m': [4.857, 4.857, 4.857, 4.857, 4.857],
    'nr.employed': [5191.0, 5191.0, 5191.0, 5191.0, 5191.0]
})

# Predict for sample customers
predictions = best_model.predict(sample_customers)
prediction_proba = best_model.predict_proba(sample_customers)

print("Sample Customer Predictions:")
print("=" * 60)
customer_profiles = [
    "35-year-old Admin, Married, University degree",
    "45-year-old Blue-collar, Married, Basic education", 
    "28-year-old Services, Single, University degree",
    "60-year-old Retired, Married, Basic education",
    "25-year-old Student, Single, University degree"
]

for i, (profile, pred, proba) in enumerate(zip(customer_profiles, predictions, prediction_proba)):
    result = "YES" if pred == 1 else "NO"
    confidence = max(proba) * 100
    print(f"Customer {i+1}: {profile}")
    print(f"  Duration: {sample_customers.iloc[i]['duration']} seconds")
    print(f"  Prediction: {result} (Confidence: {confidence:.1f}%)")
    print(f"  Probability: No={proba[0]:.3f}, Yes={proba[1]:.3f}")
    print("-" * 60)

# Business insights and recommendations
print("\n=== BUSINESS INSIGHTS AND RECOMMENDATIONS ===")
print("""
🎯 KEY FINDINGS:

1. CALL DURATION IS CRITICAL (47.4% importance)
   - Longer calls are strongly associated with successful subscriptions
   - Recommendation: Train agents to engage customers in meaningful conversations
   - Target: Aim for calls > 300 seconds for higher success rates

2. ECONOMIC CONDITIONS MATTER (25.4% importance - nr.employed)
   - Employment levels significantly impact subscription likelihood
   - Recommendation: Time campaigns during favorable economic periods
   - Monitor economic indicators before launching major campaigns

3. TIMING AND CONTEXT (Economic indicators: 7.1% + 6.9% importance)
   - Euribor rates and consumer confidence affect decisions
   - Recommendation: Analyze economic cycles for optimal campaign timing

4. DEMOGRAPHIC FACTORS (Age: 2.5% importance)
   - Age plays a moderate role in subscription decisions
   - Recommendation: Develop age-specific messaging strategies

📊 MODEL PERFORMANCE:
   - Overall Accuracy: 91.32%
   - Precision for Subscriptions: 63.3%
   - Recall for Subscriptions: 54.7%
   
🚀 ACTIONABLE RECOMMENDATIONS:

1. OPERATIONAL IMPROVEMENTS:
   - Extend call duration through better agent training
   - Develop conversation guides to maintain customer engagement
   - Set minimum call duration targets for agents

2. TIMING STRATEGY:
   - Monitor economic indicators before campaign launches
   - Schedule campaigns during periods of high employment
   - Avoid campaigns during economic uncertainty

3. CUSTOMER SEGMENTATION:
   - Focus on customers with previous positive campaign outcomes
   - Prioritize customers during optimal economic conditions
   - Develop age-specific targeting strategies

4. RESOURCE ALLOCATION:
   - Allocate more resources to high-probability prospects
   - Use model predictions to prioritize customer outreach
   - Reduce costs by avoiding low-probability contacts

💡 IMPLEMENTATION:
   - Deploy this model in production for real-time predictions
   - A/B test campaign strategies based on model insights
   - Monitor model performance and retrain quarterly
""")

# Save the complete solution
print("\n✅ DECISION TREE CLASSIFIER IMPLEMENTATION COMPLETE!")
print(f"📈 Final Model: {best_model_name} Decision Tree")
print(f"🎯 Test Accuracy: {results[best_model_name]['test_accuracy']:.2%}")
print(f"🌳 Model Complexity: {best_model.get_depth()} levels deep, {best_model.get_n_leaves()} leaves")
print("📁 All results and models have been saved for production use!")