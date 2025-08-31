# Exploratory Data Analysis
print("=== BANK MARKETING DATASET ANALYSIS ===")
print(f"Dataset shape: {df.shape}")
print(f"Dataset size: {df.size:,} total elements")

# Basic info about the dataset
print("\n=== DATASET INFO ===")
print(df.info())

# Check for missing values
print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

# Check data types
print("\n=== DATA TYPES ===")
print(df.dtypes)

# Target variable distribution
print("\n=== TARGET VARIABLE DISTRIBUTION ===")
print(df['y'].value_counts())
print(f"Percentage distribution:")
print(df['y'].value_counts(normalize=True) * 100)

# Check for duplicates
print(f"\n=== DUPLICATES ===")
print(f"Number of duplicate rows: {df.duplicated().sum()}")

# Statistical summary for numerical columns
print("\n=== NUMERICAL FEATURES SUMMARY ===")
numerical_cols = df.select_dtypes(include=[np.number]).columns
print(df[numerical_cols].describe())