# Create a complete Python implementation file for the sentiment analysis project
implementation_code = '''"""
Social Media Sentiment Analysis Project - Complete Implementation
================================================================

This module provides a comprehensive implementation of sentiment analysis
for social media data, specifically designed for entity-level analysis
of Twitter data.

Author: AI Research Assistant
Date: July 2025
Version: 1.0.0
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
import string
import json
from datetime import datetime, timedelta
from collections import Counter, defaultdict
import warnings
warnings.filterwarnings('ignore')

class SentimentAnalyzer:
    """
    A comprehensive sentiment analysis system for social media data.
    
    This class handles the complete pipeline from data loading and preprocessing
    to analysis, visualization, and report generation.
    """
    
    def __init__(self, data_path=None):
        """
        Initialize the sentiment analyzer.
        
        Args:
            data_path (str): Path to the dataset file
        """
        self.data_path = data_path
        self.df = None
        self.processed_df = None
        self.analysis_results = {}
        
        # Define sentiment colors for visualizations
        self.sentiment_colors = {
            'Positive': '#2ECC71',  # Green
            'Negative': '#E74C3C',  # Red
            'Neutral': '#95A5A6'    # Gray
        }
        
        # Setup visualization style
        plt.style.use('seaborn-v0_8')
        sns.set_palette(["#2ECC71", "#E74C3C", "#95A5A6"])
    
    def load_data(self, file_path=None):
        """
        Load the dataset from CSV file.
        
        Args:
            file_path (str): Path to the CSV file
            
        Returns:
            pd.DataFrame: Loaded dataset
        """
        if file_path:
            self.data_path = file_path
            
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"Dataset loaded successfully!")
            print(f"Shape: {self.df.shape}")
            print(f"Columns: {list(self.df.columns)}")
            return self.df
        except Exception as e:
            print(f"Error loading dataset: {e}")
            return None
    
    def clean_text(self, text):
        """
        Clean and preprocess tweet text.
        
        Args:
            text (str): Raw tweet text
            
        Returns:
            str: Cleaned text
        """
        if pd.isna(text):
            return ""
            
        # Remove URLs
        text = re.sub(r'http\\S+|www\\S+|https\\S+', '', text, flags=re.MULTILINE)
        
        # Remove user mentions and hashtags
        text = re.sub(r'@\\w+|#\\w+', '', text)
        
        # Remove special characters and digits
        text = re.sub(r'[^\\w\\s]', '', text)
        text = re.sub(r'\\d+', '', text)
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text
    
    def extract_features(self, text):
        """
        Extract text features for analysis.
        
        Args:
            text (str): Tweet text
            
        Returns:
            dict: Dictionary of extracted features
        """
        features = {}
        
        # Basic text metrics
        features['length'] = len(text)
        features['word_count'] = len(text.split())
        
        # Special character counts
        features['exclamation_count'] = text.count('!')
        features['question_count'] = text.count('?')
        features['uppercase_count'] = sum(1 for c in text if c.isupper())
        features['mention_count'] = text.count('@')
        features['hashtag_count'] = text.count('#')
        
        return features
    
    def preprocess_data(self):
        """
        Preprocess the loaded dataset.
        
        Returns:
            pd.DataFrame: Processed dataset
        """
        if self.df is None:
            print("Please load data first using load_data()")
            return None
        
        print("Starting data preprocessing...")
        
        # Create a copy for processing
        self.processed_df = self.df.copy()
        
        # Convert timestamp if present
        if 'timestamp' in self.processed_df.columns:
            self.processed_df['timestamp'] = pd.to_datetime(self.processed_df['timestamp'])
            self.processed_df['date'] = self.processed_df['timestamp'].dt.date
        
        # Clean tweet content
        if 'Tweet_content' in self.processed_df.columns:
            self.processed_df['cleaned_tweet'] = self.processed_df['Tweet_content'].apply(self.clean_text)
            
            # Extract features
            features_list = self.processed_df['Tweet_content'].apply(self.extract_features)
            feature_df = pd.DataFrame(features_list.tolist())
            self.processed_df = pd.concat([self.processed_df, feature_df], axis=1)
        
        print("Preprocessing completed!")
        return self.processed_df
    
    def analyze_sentiment_distribution(self):
        """
        Analyze overall sentiment distribution.
        
        Returns:
            dict: Sentiment distribution results
        """
        if self.processed_df is None:
            print("Please preprocess data first")
            return None
        
        sentiment_counts = self.processed_df['sentiment'].value_counts()
        sentiment_percentages = (sentiment_counts / len(self.processed_df)) * 100
        
        distribution = {
            'counts': sentiment_counts.to_dict(),
            'percentages': sentiment_percentages.to_dict()
        }
        
        self.analysis_results['sentiment_distribution'] = distribution
        return distribution
    
    def analyze_entity_sentiment(self):
        """
        Analyze sentiment by entity.
        
        Returns:
            dict: Entity sentiment analysis results
        """
        if self.processed_df is None:
            print("Please preprocess data first")
            return None
        
        # Entity volume ranking
        entity_counts = self.processed_df['entity'].value_counts()
        
        # Entity sentiment breakdown
        entity_sentiment = pd.crosstab(self.processed_df['entity'], 
                                     self.processed_df['sentiment'], 
                                     normalize='index') * 100
        
        # Most positive and negative entities
        most_positive = entity_sentiment['Positive'].sort_values(ascending=False)
        most_negative = entity_sentiment['Negative'].sort_values(ascending=False)
        
        entity_analysis = {
            'volume_ranking': entity_counts.to_dict(),
            'sentiment_breakdown': entity_sentiment.to_dict(),
            'most_positive': most_positive.to_dict(),
            'most_negative': most_negative.to_dict()
        }
        
        self.analysis_results['entity_sentiment'] = entity_analysis
        return entity_analysis
    
    def analyze_temporal_trends(self):
        """
        Analyze sentiment trends over time.
        
        Returns:
            dict: Temporal analysis results
        """
        if self.processed_df is None or 'date' not in self.processed_df.columns:
            print("Date information not available for temporal analysis")
            return None
        
        # Daily sentiment counts
        daily_sentiment = self.processed_df.groupby(['date', 'sentiment']).size().unstack(fill_value=0)
        
        # Recent trends (last 7 days)
        recent_dates = sorted(self.processed_df['date'].unique())[-7:]
        recent_trends = daily_sentiment.loc[daily_sentiment.index.isin(recent_dates)]
        
        temporal_analysis = {
            'daily_sentiment': daily_sentiment.to_dict(),
            'recent_trends': recent_trends.to_dict(),
            'date_range': {
                'start': str(self.processed_df['date'].min()),
                'end': str(self.processed_df['date'].max())
            }
        }
        
        self.analysis_results['temporal_trends'] = temporal_analysis
        return temporal_analysis
    
    def analyze_text_characteristics(self):
        """
        Analyze text characteristics by sentiment.
        
        Returns:
            dict: Text analysis results
        """
        if self.processed_df is None:
            print("Please preprocess data first")
            return None
        
        # Text statistics by sentiment
        text_cols = ['length', 'word_count', 'exclamation_count', 'question_count']
        available_cols = [col for col in text_cols if col in self.processed_df.columns]
        
        if available_cols:
            text_stats = self.processed_df.groupby('sentiment')[available_cols].mean()
            
            text_analysis = {
                'statistics_by_sentiment': text_stats.to_dict(),
                'available_metrics': available_cols
            }
            
            self.analysis_results['text_characteristics'] = text_analysis
            return text_analysis
        else:
            print("Text feature columns not found")
            return None
    
    def generate_insights(self):
        """
        Generate key insights from the analysis.
        
        Returns:
            dict: Generated insights
        """
        insights = {
            'key_findings': [],
            'recommendations': [],
            'alerts': []
        }
        
        # Sentiment distribution insights
        if 'sentiment_distribution' in self.analysis_results:
            dist = self.analysis_results['sentiment_distribution']['percentages']
            pos_pct = dist.get('Positive', 0)
            neg_pct = dist.get('Negative', 0)
            
            if pos_pct > neg_pct + 5:
                insights['key_findings'].append(f"Overall positive sentiment dominates ({pos_pct:.1f}% vs {neg_pct:.1f}%)")
            elif neg_pct > pos_pct + 5:
                insights['key_findings'].append(f"Overall negative sentiment dominates ({neg_pct:.1f}% vs {pos_pct:.1f}%)")
                insights['alerts'].append("High negative sentiment detected - monitor for reputation risks")
            else:
                insights['key_findings'].append("Sentiment distribution is balanced across categories")
        
        # Entity insights
        if 'entity_sentiment' in self.analysis_results:
            volume = self.analysis_results['entity_sentiment']['volume_ranking']
            pos_entities = self.analysis_results['entity_sentiment']['most_positive']
            neg_entities = self.analysis_results['entity_sentiment']['most_negative']
            
            top_entity = list(volume.keys())[0]
            most_pos_entity = list(pos_entities.keys())[0]
            most_neg_entity = list(neg_entities.keys())[0]
            
            insights['key_findings'].append(f"{top_entity} has highest mention volume ({volume[top_entity]} tweets)")
            insights['key_findings'].append(f"{most_pos_entity} shows most positive sentiment ({pos_entities[most_pos_entity]:.1f}%)")
            insights['key_findings'].append(f"{most_neg_entity} shows most negative sentiment ({neg_entities[most_neg_entity]:.1f}%)")
            
            # Recommendations
            insights['recommendations'].append(f"Leverage {most_pos_entity}'s positive sentiment for partnerships")
            insights['recommendations'].append(f"Monitor {most_neg_entity} for reputation management")
            insights['recommendations'].append(f"Focus engagement efforts on {top_entity} (highest volume)")
        
        self.analysis_results['insights'] = insights
        return insights
    
    def create_summary_report(self):
        """
        Create a comprehensive summary report.
        
        Returns:
            dict: Complete analysis summary
        """
        if self.processed_df is None:
            print("Please preprocess data first")
            return None
        
        # Run all analyses
        self.analyze_sentiment_distribution()
        self.analyze_entity_sentiment()
        self.analyze_temporal_trends()
        self.analyze_text_characteristics()
        self.generate_insights()
        
        # Create summary
        summary = {
            'dataset_overview': {
                'total_tweets': len(self.processed_df),
                'unique_entities': self.processed_df['entity'].nunique(),
                'date_range': self.analysis_results.get('temporal_trends', {}).get('date_range', {}),
                'columns': list(self.processed_df.columns)
            },
            'analysis_results': self.analysis_results,
            'generated_at': datetime.now().isoformat()
        }
        
        return summary
    
    def save_results(self, output_path='sentiment_analysis_results.json'):
        """
        Save analysis results to JSON file.
        
        Args:
            output_path (str): Output file path
        """
        summary = self.create_summary_report()
        
        if summary:
            with open(output_path, 'w') as f:
                json.dump(summary, f, indent=2, default=str)
            print(f"Results saved to {output_path}")
    
    def print_summary(self):
        """
        Print a formatted summary of the analysis.
        """
        if not self.analysis_results:
            summary = self.create_summary_report()
        
        print("\\n" + "="*60)
        print("SENTIMENT ANALYSIS SUMMARY REPORT")
        print("="*60)
        
        # Dataset overview
        print(f"\\nDATASET OVERVIEW:")
        print(f"  Total tweets: {len(self.processed_df):,}")
        print(f"  Unique entities: {self.processed_df['entity'].nunique()}")
        
        # Sentiment distribution
        if 'sentiment_distribution' in self.analysis_results:
            print(f"\\nSENTIMENT DISTRIBUTION:")
            dist = self.analysis_results['sentiment_distribution']
            for sentiment, count in dist['counts'].items():
                pct = dist['percentages'][sentiment]
                print(f"  {sentiment}: {count:,} tweets ({pct:.1f}%)")
        
        # Top entities
        if 'entity_sentiment' in self.analysis_results:
            print(f"\\nTOP ENTITIES BY VOLUME:")
            volume = self.analysis_results['entity_sentiment']['volume_ranking']
            for i, (entity, count) in enumerate(list(volume.items())[:5], 1):
                print(f"  {i}. {entity}: {count} mentions")
        
        # Key insights
        if 'insights' in self.analysis_results:
            insights = self.analysis_results['insights']
            
            print(f"\\nKEY FINDINGS:")
            for finding in insights['key_findings']:
                print(f"  • {finding}")
            
            print(f"\\nRECOMMENDATIONS:")
            for rec in insights['recommendations']:
                print(f"  • {rec}")
            
            if insights['alerts']:
                print(f"\\nALERTS:")
                for alert in insights['alerts']:
                    print(f"  ⚠️  {alert}")
        
        print("\\n" + "="*60)


def main():
    """
    Main function demonstrating the sentiment analyzer usage.
    """
    print("Social Media Sentiment Analysis Project")
    print("=====================================\\n")
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer()
    
    # For demonstration, create sample data if file doesn't exist
    try:
        # Try to load existing data
        df = analyzer.load_data('sample_twitter_sentiment_data.csv')
    except:
        print("Sample data file not found. Please ensure the dataset is available.")
        return
    
    # Preprocess data
    processed_df = analyzer.preprocess_data()
    
    if processed_df is not None:
        # Run complete analysis
        analyzer.print_summary()
        
        # Save results
        analyzer.save_results('comprehensive_sentiment_analysis.json')
        
        print("\\nAnalysis complete! Results saved to comprehensive_sentiment_analysis.json")
    else:
        print("Failed to process data. Please check your dataset.")


if __name__ == "__main__":
    main()
'''

# Save the implementation code to a Python file
with open('sentiment_analysis_implementation.py', 'w') as f:
    f.write(implementation_code)

print("Complete sentiment analysis implementation saved!")
print("File: sentiment_analysis_implementation.py")
print("\nTo use this implementation:")
print("1. Ensure you have the required libraries installed")
print("2. Place your Twitter dataset CSV file in the same directory")
print("3. Run: python sentiment_analysis_implementation.py")
print("\nThe implementation includes:")
print("✅ Complete data preprocessing pipeline")
print("✅ Comprehensive sentiment analysis functions")
print("✅ Entity-level analysis capabilities")
print("✅ Temporal trend analysis")
print("✅ Text feature extraction")
print("✅ Insight generation")
print("✅ JSON report export")
print("✅ Formatted summary printing")