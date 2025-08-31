# Prepare data for histogram - distribution of population across all countries
print("Preparing data for population distribution histogram...")

# Get all population values in millions
all_populations = viz_df['Population_Millions'].values

print(f"Population statistics:")
print(f"Min: {all_populations.min():.2f} million")
print(f"Max: {all_populations.max():.2f} million")
print(f"Mean: {all_populations.mean():.2f} million")
print(f"Median: {np.median(all_populations):.2f} million")
print(f"Standard deviation: {np.std(all_populations):.2f} million")

# Create bins for the histogram
print(f"\nTotal countries: {len(all_populations)}")

# Let's look at the distribution in more detail
print("\nPopulation distribution ranges:")
ranges = [
    (0, 1, "< 1 million"),
    (1, 5, "1-5 million"),
    (5, 10, "5-10 million"),
    (10, 50, "10-50 million"),
    (50, 100, "50-100 million"),
    (100, 500, "100-500 million"),
    (500, 1500, "> 500 million")
]

for min_val, max_val, label in ranges:
    count = len(all_populations[(all_populations >= min_val) & (all_populations < max_val)])
    print(f"{label}: {count} countries")

# Create histogram data with appropriate bins
# Use logarithmic bins due to the wide range
bins = [0, 1, 5, 10, 25, 50, 100, 250, 500, 1000, 1500]
hist_data = []

for i in range(len(bins)-1):
    min_val = bins[i]
    max_val = bins[i+1]
    count = len(all_populations[(all_populations >= min_val) & (all_populations < max_val)])
    if i == len(bins)-2:  # Last bin includes max value
        count = len(all_populations[(all_populations >= min_val) & (all_populations <= max_val)])
    
    bin_label = f"{min_val}-{max_val}"
    if max_val == 1500:
        bin_label = f"{min_val}+"
    
    hist_data.append({
        "Population_Range": bin_label,
        "Count": count,
        "Min": min_val,
        "Max": max_val
    })

hist_df = pd.DataFrame(hist_data)
print("\nHistogram data:")
print(hist_df)

# Convert to list for chart creation
histogram_data = hist_df.to_dict('records')
print(f"\nHistogram data prepared with {len(histogram_data)} bins")