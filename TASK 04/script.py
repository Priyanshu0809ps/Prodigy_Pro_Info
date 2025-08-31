# Create a comprehensive sentiment analysis project structure with example code
import os
import json

# Create project structure
project_structure = {
    "sentiment_analysis_project": {
        "data": {
            "raw": "Raw Twitter data",
            "processed": "Cleaned and preprocessed data",
            "models": "Trained models"
        },
        "src": {
            "data_preprocessing": "Text cleaning and preparation",
            "feature_extraction": "Feature engineering",
            "models": "Machine learning models",
            "visualization": "Charts and dashboards",
            "utils": "Helper functions"
        },
        "notebooks": {
            "exploratory_analysis": "Data exploration",
            "model_training": "Model development",
            "evaluation": "Performance analysis"
        },
        "app": {
            "templates": "HTML templates",
            "static": "CSS, JS, images",
            "main.py": "Flask/Streamlit app"
        },
        "requirements.txt": "Dependencies",
        "README.md": "Project documentation"
    }
}

# Create sample configuration file
config = {
    "data_source": {
        "twitter_dataset": "https://www.kaggle.com/datasets/jp797498e/twitter-entity-sentiment-analysis",
        "columns": ["Tweet_ID", "entity", "sentiment", "Tweet_content"]
    },
    "preprocessing": {
        "steps": [
            "Remove URLs and mentions",
            "Remove hashtags",
            "Remove special characters",
            "Convert to lowercase",
            "Remove stopwords",
            "Lemmatization",
            "Handle negations"
        ]
    },
    "models": {
        "traditional_ml": ["Naive Bayes", "SVM", "Logistic Regression"],
        "deep_learning": ["LSTM", "BiLSTM", "BERT", "RoBERTa"],
        "evaluation_metrics": ["Accuracy", "Precision", "Recall", "F1-Score"]
    },
    "visualization": {
        "charts": ["Word Clouds", "Sentiment Distribution", "Time Series", "Entity Analysis"],
        "dashboard_features": ["Real-time monitoring", "Interactive filters", "Export options"]
    }
}

# Save configuration
with open('project_config.json', 'w') as f:
    json.dump(config, f, indent=2)

print("Project configuration created!")
print(json.dumps(project_structure, indent=2))