# Process the World Bank population data
print("Processing World Bank population data...")

# Extract country names and population values
countries = []
populations = []
country_codes = []

for idx, row in df.iterrows():
    if row['value'] is not None:  # Skip null values
        country_info = row['country']
        population = row['value']
        country_code = row['countryiso3code']
        
        # Extract country name (country field is a dictionary)
        if isinstance(country_info, dict) and 'value' in country_info:
            country_name = country_info['value']
        else:
            country_name = str(country_info)
        
        countries.append(country_name)
        populations.append(population)
        country_codes.append(country_code)

# Create a clean DataFrame
clean_df = pd.DataFrame({
    'Country': countries,
    'Population': populations,
    'Country_Code': country_codes
})

print(f"Cleaned dataset shape: {clean_df.shape}")
print("\nFirst 10 rows of cleaned data:")
print(clean_df.head(10))

# Remove regional aggregates and keep only individual countries
# We'll filter out entries that are clearly regional aggregates
regional_keywords = ['Africa', 'Asia', 'Europe', 'World', 'America', 'Caribbean', 'Pacific', 'Arab', 'OECD', 'income', 'Small states', 'Central Europe', 'East Asia', 'Latin America', 'Middle East', 'South Asia', 'Sub-Saharan']

def is_individual_country(country_name):
    """Check if the entry is an individual country (not a regional aggregate)"""
    for keyword in regional_keywords:
        if keyword in country_name:
            return False
    return True

# Filter for individual countries only
countries_df = clean_df[clean_df['Country'].apply(is_individual_country)].copy()
countries_df = countries_df[countries_df['Population'] > 0]  # Remove zero populations

print(f"\nIndividual countries dataset shape: {countries_df.shape}")
print(f"Population range: {countries_df['Population'].min():,.0f} to {countries_df['Population'].max():,.0f}")

# Sort by population for better visualization
countries_df = countries_df.sort_values('Population', ascending=False)
print("\nTop 10 most populous countries:")
print(countries_df.head(10))

# Convert population to millions for better readability
countries_df['Population_Millions'] = countries_df['Population'] / 1_000_000
print("\nTop 10 most populous countries (in millions):")
print(countries_df[['Country', 'Population_Millions']].head(10))