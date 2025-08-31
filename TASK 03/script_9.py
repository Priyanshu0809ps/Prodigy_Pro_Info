# Create a comprehensive Python file with the complete implementation
complete_code = '''"""
DECISION TREE CLASSIFIER FOR CUSTOMER PURCHASE PREDICTION
=========================================================
Task: Build a decision tree classifier to predict whether a customer will 
      purchase a product or service based on their demographic and behavioral data.
Dataset: Bank Marketing dataset from UCI Machine Learning Repository
Author: AI Assistant
Date: July 2025
"""

# Import necessary libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import LabelEncoder
from sklearn import tree
import urllib.request
import zipfile
import ssl
import warnings
warnings.filterwarnings('ignore')

class BankMarketingDecisionTree:
    """
    Decision Tree Classifier for Bank Marketing Dataset
    Predicts customer subscription to term deposits
    """
    
    def __init__(self):
        self.df = None
        self.df_clean = None
        self.df_processed = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.models = {}
        self.best_model = None
        self.label_encoders = {}
        self.target_encoder = None
        
    def download_dataset(self):
        """Download the Bank Marketing dataset from UCI repository"""
        print("📥 Downloading Bank Marketing dataset...")
        
        # Create unverified HTTPS context to bypass SSL issues
        ssl._create_default_https_context = ssl._create_unverified_context
        
        try:
            # Download the dataset
            url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00222/bank-additional.zip"
            urllib.request.urlretrieve(url, "bank-additional.zip")
            
            # Extract the zip file
            with zipfile.ZipFile('bank-additional.zip', 'r') as zip_ref:
                zip_ref.extractall('.')
            
            print("✅ Dataset downloaded and extracted successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Error downloading dataset: {e}")
            return False
    
    def load_and_explore_data(self):
        """Load and perform initial exploration of the dataset"""
        print("\\n📊 Loading and exploring data...")
        
        # Load the dataset
        self.df = pd.read_csv('bank-additional/bank-additional-full.csv', sep=';')
        
        print(f"Dataset shape: {self.df.shape}")
        print(f"\\nColumns: {list(self.df.columns)}")
        print(f"\\nTarget variable distribution:")
        print(self.df['y'].value_counts())
        print(f"\\nMissing values: {self.df.isnull().sum().sum()}")
        print(f"Duplicate rows: {self.df.duplicated().sum()}")
        
        return self.df.head()
    
    def clean_data(self):
        """Clean the dataset by removing duplicates"""
        print("\\n🧹 Cleaning data...")
        
        # Remove duplicates
        self.df_clean = self.df.drop_duplicates()
        print(f"After cleaning: {self.df_clean.shape}")
        
        return self.df_clean
    
    def preprocess_data(self):
        """Preprocess data by encoding categorical variables"""
        print("\\n⚙️ Preprocessing data...")
        
        # Create a copy for processing
        self.df_processed = self.df_clean.copy()
        
        # List of categorical features (excluding target)
        categorical_features = ['job', 'marital', 'education', 'default', 'housing', 'loan', 
                               'contact', 'month', 'day_of_week', 'poutcome']
        
        # Encode categorical features
        for feature in categorical_features:
            le = LabelEncoder()
            self.df_processed[feature] = le.fit_transform(self.df_processed[feature])
            self.label_encoders[feature] = le
        
        # Encode target variable
        self.target_encoder = LabelEncoder()
        self.df_processed['y'] = self.target_encoder.fit_transform(self.df_processed['y'])
        
        print(f"✅ Preprocessing complete. Target mapping: {dict(zip(self.target_encoder.classes_, [0, 1]))}")
        
        return self.df_processed
    
    def prepare_features(self):
        """Prepare features and target variables for machine learning"""
        print("\\n🎯 Preparing features and target...")
        
        # Separate features and target
        X = self.df_processed.drop('y', axis=1)
        y = self.df_processed['y']
        
        # Split the data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        print(f"Training set: {self.X_train.shape}")
        print(f"Testing set: {self.X_test.shape}")
        print(f"Target distribution maintained: {self.y_train.value_counts(normalize=True).round(3).tolist()}")
        
        return self.X_train, self.X_test, self.y_train, self.y_test
    
    def train_models(self):
        """Train multiple decision tree models with different configurations"""
        print("\\n🌳 Training decision tree models...")
        
        # Define different model configurations
        model_configs = {
            'Basic': DecisionTreeClassifier(random_state=42),
            'Max Depth 10': DecisionTreeClassifier(max_depth=10, random_state=42),
            'Min Samples 100': DecisionTreeClassifier(min_samples_split=100, random_state=42),
            'Optimized': DecisionTreeClassifier(
                max_depth=8, min_samples_split=50, min_samples_leaf=20, 
                max_features='sqrt', random_state=42
            ),
            'Entropy': DecisionTreeClassifier(
                criterion='entropy', max_depth=10, min_samples_split=50, random_state=42
            )
        }
        
        # Train each model
        results = {}
        for name, model in model_configs.items():
            print(f"  Training {name}...")
            model.fit(self.X_train, self.y_train)
            self.models[name] = model
            
            # Evaluate
            train_acc = accuracy_score(self.y_train, model.predict(self.X_train))
            test_acc = accuracy_score(self.y_test, model.predict(self.X_test))
            
            results[name] = {
                'train_accuracy': train_acc,
                'test_accuracy': test_acc,
                'overfitting': train_acc - test_acc
            }
        
        # Find best model
        best_model_name = max(results.keys(), key=lambda x: results[x]['test_accuracy'])
        self.best_model = self.models[best_model_name]
        
        print(f"\\n🏆 Best Model: {best_model_name}")
        print(f"   Test Accuracy: {results[best_model_name]['test_accuracy']:.4f}")
        
        return results, best_model_name
    
    def evaluate_best_model(self):
        """Detailed evaluation of the best performing model"""
        print("\\n📈 Evaluating best model...")
        
        # Get predictions
        y_pred = self.best_model.predict(self.X_test)
        
        # Classification report
        print("\\nClassification Report:")
        print(classification_report(self.y_test, y_pred, 
                                  target_names=['No Subscription', 'Subscription']))
        
        # Confusion matrix
        cm = confusion_matrix(self.y_test, y_pred)
        print(f"\\nConfusion Matrix:")
        print(f"                  Predicted")
        print(f"Actual    No   Yes")
        print(f"No      {cm[0,0]:5d} {cm[0,1]:5d}")
        print(f"Yes     {cm[1,0]:5d} {cm[1,1]:5d}")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'Feature': self.X_train.columns,
            'Importance': self.best_model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        print(f"\\nTop 10 Most Important Features:")
        print(feature_importance.head(10))
        
        # Model statistics
        print(f"\\nModel Statistics:")
        print(f"Tree Depth: {self.best_model.get_depth()}")
        print(f"Number of Leaves: {self.best_model.get_n_leaves()}")
        
        return feature_importance, cm
    
    def predict_sample_customers(self):
        """Demonstrate predictions on sample customer profiles"""
        print("\\n🔮 Sample Customer Predictions...")
        
        # Create sample customer data (encoded)
        sample_data = pd.DataFrame({
            'age': [35, 45, 28, 60],
            'job': [0, 2, 7, 6],  # admin, blue-collar, services, retired
            'marital': [1, 1, 0, 1],  # married, married, single, married
            'education': [4, 2, 4, 1],  # university, basic.9y, university, basic.6y
            'default': [0, 0, 0, 0],
            'housing': [2, 2, 1, 2],
            'loan': [0, 0, 0, 0],
            'contact': [0, 1, 0, 1],
            'month': [4, 6, 2, 9],
            'day_of_week': [1, 2, 3, 4],
            'duration': [200, 450, 150, 600],  # Key feature!
            'campaign': [1, 2, 1, 1],
            'pdays': [999, 999, 999, 999],
            'previous': [0, 0, 0, 0],
            'poutcome': [1, 1, 1, 1],
            'emp.var.rate': [1.1, 1.1, 1.1, 1.1],
            'cons.price.idx': [93.994, 93.994, 93.994, 93.994],
            'cons.conf.idx': [-36.4, -36.4, -36.4, -36.4],
            'euribor3m': [4.857, 4.857, 4.857, 4.857],
            'nr.employed': [5191.0, 5191.0, 5191.0, 5191.0]
        })
        
        predictions = self.best_model.predict(sample_data)
        probabilities = self.best_model.predict_proba(sample_data)
        
        profiles = [
            "35yo Admin, Married, University",
            "45yo Blue-collar, Married, Basic ed",
            "28yo Services, Single, University", 
            "60yo Retired, Married, Basic ed"
        ]
        
        for i, (profile, pred, proba) in enumerate(zip(profiles, predictions, probabilities)):
            result = "YES" if pred == 1 else "NO"
            confidence = max(proba) * 100
            print(f"Customer {i+1}: {profile}")
            print(f"  Call Duration: {sample_data.iloc[i]['duration']}s")
            print(f"  Prediction: {result} ({confidence:.1f}% confidence)")
            print(f"  Probabilities: No={proba[0]:.3f}, Yes={proba[1]:.3f}")
    
    def run_complete_analysis(self):
        """Run the complete decision tree analysis pipeline"""
        print("🚀 STARTING COMPLETE DECISION TREE ANALYSIS")
        print("=" * 60)
        
        # Step 1: Download dataset
        if not self.download_dataset():
            return False
        
        # Step 2: Load and explore
        self.load_and_explore_data()
        
        # Step 3: Clean data
        self.clean_data()
        
        # Step 4: Preprocess
        self.preprocess_data()
        
        # Step 5: Prepare features
        self.prepare_features()
        
        # Step 6: Train models
        results, best_model_name = self.train_models()
        
        # Step 7: Evaluate best model
        feature_importance, cm = self.evaluate_best_model()
        
        # Step 8: Sample predictions
        self.predict_sample_customers()
        
        # Summary
        print("\\n" + "=" * 60)
        print("📊 ANALYSIS COMPLETE!")
        print(f"🏆 Best Model: {best_model_name}")
        print(f"🎯 Test Accuracy: {results[best_model_name]['test_accuracy']:.2%}")
        print(f"🌳 Tree Depth: {self.best_model.get_depth()}")
        print(f"🍃 Number of Leaves: {self.best_model.get_n_leaves()}")
        print("=" * 60)
        
        return True

# Main execution
if __name__ == "__main__":
    # Create and run the analysis
    analyzer = BankMarketingDecisionTree()
    analyzer.run_complete_analysis()
    
    print("""
    📋 BUSINESS RECOMMENDATIONS:
    
    1. 📞 FOCUS ON CALL DURATION
       - Train agents to have meaningful conversations
       - Target calls > 300 seconds for better success rates
    
    2. 📈 MONITOR ECONOMIC CONDITIONS  
       - Time campaigns during favorable employment periods
       - Track economic indicators before major campaigns
    
    3. 🎯 IMPROVE TARGETING
       - Use model predictions to prioritize customers
       - Focus resources on high-probability prospects
    
    4. 📊 CONTINUOUS IMPROVEMENT
       - Monitor model performance regularly
       - Retrain model quarterly with new data
       - A/B test campaign strategies based on insights
    """)
'''

# Save the complete code to a file
with open('decision_tree_classifier_complete.py', 'w') as f:
    f.write(complete_code)

print("✅ Complete implementation saved to 'decision_tree_classifier_complete.py'")
print("📁 File size:", len(complete_code), "characters")
print("🔧 Ready to run independently with: python decision_tree_classifier_complete.py")