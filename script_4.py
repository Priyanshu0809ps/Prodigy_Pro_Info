# Create a comprehensive dataset and save it as CSV for the user
print("Creating comprehensive population dataset for export...")

# Create a full dataset with all countries
export_df = viz_df.copy()
export_df['Population_Formatted'] = export_df['Population'].apply(lambda x: f"{x:,.0f}")
export_df['Population_Millions_Formatted'] = export_df['Population_Millions'].apply(lambda x: f"{x:.2f}")

# Add population ranking
export_df['Population_Rank'] = export_df['Population'].rank(ascending=False, method='dense').astype(int)

# Reorder columns for better presentation
export_df = export_df[['Population_Rank', 'Country', 'Country_Code', 'Population', 'Population_Formatted', 'Population_Millions', 'Population_Millions_Formatted']]

# Sort by population rank
export_df = export_df.sort_values('Population_Rank')

print(f"Export dataset created with {len(export_df)} countries")
print("\nTop 10 countries preview:")
print(export_df.head(10))

# Save to CSV
export_df.to_csv('world_population_2022.csv', index=False)
print("\nDataset saved as 'world_population_2022.csv'")

# Create summary statistics
print("\n" + "="*50)
print("POPULATION ANALYSIS SUMMARY")
print("="*50)

print(f"\nTotal countries analyzed: {len(export_df)}")
print(f"Data year: 2022")
print(f"Data source: World Bank (SP.POP.TOTL indicator)")

print(f"\nPopulation statistics:")
print(f"  Global population (sum): {export_df['Population'].sum():,.0f}")
print(f"  Average country population: {export_df['Population'].mean():,.0f}")
print(f"  Median country population: {export_df['Population'].median():,.0f}")
print(f"  Largest country: {export_df.iloc[0]['Country']} ({export_df.iloc[0]['Population_Formatted']})")
print(f"  Smallest country: {export_df.iloc[-1]['Country']} ({export_df.iloc[-1]['Population_Formatted']})")

print(f"\nPopulation distribution:")
print(f"  Countries with > 100 million: {len(export_df[export_df['Population'] > 100_000_000])}")
print(f"  Countries with 10-100 million: {len(export_df[(export_df['Population'] >= 10_000_000) & (export_df['Population'] <= 100_000_000)])}")
print(f"  Countries with 1-10 million: {len(export_df[(export_df['Population'] >= 1_000_000) & (export_df['Population'] < 10_000_000)])}")
print(f"  Countries with < 1 million: {len(export_df[export_df['Population'] < 1_000_000])}")

print(f"\nTop 5 most populous countries:")
for i in range(5):
    country = export_df.iloc[i]
    print(f"  {i+1}. {country['Country']}: {country['Population_Formatted']}")

print(f"\nTop 5 least populous countries:")
for i in range(5):
    country = export_df.iloc[-(i+1)]
    print(f"  {len(export_df)-i}. {country['Country']}: {country['Population_Formatted']}")

# Calculate percentages
total_pop = export_df['Population'].sum()
print(f"\nPopulation concentration:")
top_10_pop = export_df.head(10)['Population'].sum()
top_20_pop = export_df.head(20)['Population'].sum()
print(f"  Top 10 countries represent: {(top_10_pop/total_pop)*100:.1f}% of global population")
print(f"  Top 20 countries represent: {(top_20_pop/total_pop)*100:.1f}% of global population")

print("\nData export complete!")