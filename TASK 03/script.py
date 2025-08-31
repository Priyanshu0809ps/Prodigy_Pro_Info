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
import warnings
warnings.filterwarnings('ignore')

# Download the Bank Marketing dataset
import urllib.request
import ssl

# Create unverified HTTPS context to bypass SSL issues
ssl._create_default_https_context = ssl._create_unverified_context

# Download the dataset
url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00222/bank-additional.zip"
try:
    urllib.request.urlretrieve(url, "bank-additional.zip")
    print("Dataset downloaded successfully!")
except Exception as e:
    print(f"Error downloading dataset: {e}")
    # We'll create a sample dataset for demonstration
    print("Creating sample dataset for demonstration...")