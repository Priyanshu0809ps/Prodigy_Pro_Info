# Better filtering to get individual countries only
print("Filtering for individual countries only...")

# More comprehensive list of regional/aggregate keywords to exclude
exclude_keywords = [
    'Africa', 'Asia', 'Europe', 'World', 'America', 'Caribbean', 'Pacific', 'Arab', 
    'OECD', 'income', 'Small states', 'Central Europe', 'East Asia', 'Latin America', 
    'Middle East', 'South Asia', 'Sub-Saharan', 'IDA', 'IBRD', 'demographic', 
    'developed', 'developing', 'Least developed', 'Euro area', 'European Union',
    'North America', 'fragile', 'conflict', 'states', 'small', 'classification',
    'dividend', 'total', 'only', 'blend', 'Pre-demographic', 'Post-demographic',
    'Early-demographic', 'Late-demographic', 'European', 'Union', 'heavily',
    'indebted', 'poor', 'HIPC', 'upper', 'lower', 'middle', 'high', 'Fragile',
    'Heavily indebted'
]

def is_individual_country_strict(country_name):
    """Strictly check if the entry is an individual country"""
    country_lower = country_name.lower()
    for keyword in exclude_keywords:
        if keyword.lower() in country_lower:
            return False
    return True

# Apply strict filtering
individual_countries_df = clean_df[clean_df['Country'].apply(is_individual_country_strict)].copy()
individual_countries_df = individual_countries_df[individual_countries_df['Population'] > 0]

print(f"Individual countries after strict filtering: {individual_countries_df.shape}")

# Sort by population
individual_countries_df = individual_countries_df.sort_values('Population', ascending=False)
individual_countries_df['Population_Millions'] = individual_countries_df['Population'] / 1_000_000

print("\nTop 15 most populous countries (individual countries only):")
print(individual_countries_df[['Country', 'Population_Millions']].head(15))

# Let's also check the bottom 10 to see if we have valid small countries
print("\nBottom 10 least populous countries:")
print(individual_countries_df[['Country', 'Population_Millions']].tail(10))

# Basic statistics
print(f"\nDataset statistics:")
print(f"Total countries: {len(individual_countries_df)}")
print(f"Population range: {individual_countries_df['Population'].min():,.0f} to {individual_countries_df['Population'].max():,.0f}")
print(f"Mean population: {individual_countries_df['Population'].mean():,.0f}")
print(f"Median population: {individual_countries_df['Population'].median():,.0f}")

# Create a copy for visualization
viz_df = individual_countries_df.copy()
print(f"\nData ready for visualization with {len(viz_df)} countries")