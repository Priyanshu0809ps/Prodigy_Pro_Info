# Create additional analysis for regional population distribution
print("Creating regional population analysis...")

# Let's create a regional breakdown analysis
# We'll fetch more data from the API to get some regional aggregates
regional_url = "https://api.worldbank.org/v2/country/WLD;EAS;ECS;LCN;MEA;NAC;SAS;SSF/indicator/SP.POP.TOTL?format=json&per_page=50&date=2022"

try:
    response = requests.get(regional_url)
    if response.status_code == 200:
        regional_data = response.json()
        if len(regional_data) > 1:
            regional_df = pd.DataFrame(regional_data[1])
            
            # Extract region data
            regions = []
            populations = []
            
            for idx, row in regional_df.iterrows():
                if row['value'] is not None:
                    country_info = row['country']
                    population = row['value']
                    
                    if isinstance(country_info, dict) and 'value' in country_info:
                        region_name = country_info['value']
                    else:
                        region_name = str(country_info)
                    
                    regions.append(region_name)
                    populations.append(population)
            
            regional_analysis_df = pd.DataFrame({
                'Region': regions,
                'Population': populations,
                'Population_Millions': [p/1_000_000 for p in populations]
            })
            
            print("Regional data successfully fetched:")
            print(regional_analysis_df)
            
    else:
        print("Could not fetch regional data")
        
except Exception as e:
    print(f"Error fetching regional data: {e}")

# Let's also create age distribution analysis from our country data
print("\nCreating population size category analysis...")

# Categorize countries by population size
def categorize_by_population(pop):
    if pop >= 100_000_000:
        return "Very Large (>100M)"
    elif pop >= 50_000_000:
        return "Large (50-100M)"
    elif pop >= 10_000_000:
        return "Medium (10-50M)"
    elif pop >= 1_000_000:
        return "Small (1-10M)"
    else:
        return "Very Small (<1M)"

viz_df['Population_Category'] = viz_df['Population'].apply(categorize_by_population)

# Count countries in each category
category_counts = viz_df['Population_Category'].value_counts()
print("Countries by population category:")
print(category_counts)

# Create data for pie chart
pie_data = []
for category, count in category_counts.items():
    pie_data.append({
        "Category": category,
        "Count": count,
        "Percentage": round((count / len(viz_df)) * 100, 1)
    })

print("\nPie chart data:")
for item in pie_data:
    print(f"{item['Category']}: {item['Count']} countries ({item['Percentage']}%)")

# Create summary statistics for additional insights
print("\n" + "="*60)
print("ADDITIONAL POPULATION INSIGHTS")
print("="*60)

# Top 5 vs Bottom 5 comparison
top_5_total = viz_df.head(5)['Population'].sum()
bottom_5_total = viz_df.tail(5)['Population'].sum()
all_countries_total = viz_df['Population'].sum()

print(f"\nPopulation concentration analysis:")
print(f"Top 5 countries total population: {top_5_total:,.0f}")
print(f"Bottom 5 countries total population: {bottom_5_total:,.0f}")
print(f"Top 5 vs Bottom 5 ratio: {top_5_total/bottom_5_total:,.0f}:1")
print(f"Top 5 as % of total: {(top_5_total/all_countries_total)*100:.1f}%")

# Countries above/below global average
global_avg = viz_df['Population'].mean()
above_avg = len(viz_df[viz_df['Population'] > global_avg])
below_avg = len(viz_df[viz_df['Population'] <= global_avg])

print(f"\nCountries vs global average ({global_avg:,.0f}):")
print(f"Above average: {above_avg} countries")
print(f"Below average: {below_avg} countries")

# Population milestones
print(f"\nPopulation milestones:")
print(f"Countries with >1 billion: {len(viz_df[viz_df['Population'] > 1_000_000_000])}")
print(f"Countries with >500 million: {len(viz_df[viz_df['Population'] > 500_000_000])}")
print(f"Countries with >100 million: {len(viz_df[viz_df['Population'] > 100_000_000])}")
print(f"Countries with >50 million: {len(viz_df[viz_df['Population'] > 50_000_000])}")
print(f"Countries with <100,000: {len(viz_df[viz_df['Population'] < 100_000])}")