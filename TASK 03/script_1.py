# Extract the zip file
import zipfile
import os

# Extract the zip file
with zipfile.ZipFile('bank-additional.zip', 'r') as zip_ref:
    zip_ref.extractall('.')

# List the extracted files
print("Extracted files:")
for file in os.listdir('.'):
    if file.endswith('.csv'):
        print(f"- {file}")

# Load the main dataset
df = pd.read_csv('bank-additional/bank-additional-full.csv', sep=';')
print(f"\nDataset shape: {df.shape}")
print(f"Dataset columns: {df.columns.tolist()}")
print(f"\nFirst few rows:")
print(df.head())