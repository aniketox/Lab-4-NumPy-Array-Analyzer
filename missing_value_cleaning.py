import pandas as pd

n = int(input())
records = []

for _ in range(n):
    category, value = input().split()
    records.append({"category": category, "value": value})

df = pd.DataFrame(records)

# Convert numeric values; "NA" becomes a missing value.
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count missing values before filling.
missing_count = int(df["value"].isna().sum())

# Fill each missing value with the mean of its own category.
category_means = df.groupby("category")["value"].transform("mean")
df["value"] = df["value"].fillna(category_means)

# Save the cleaned records.
df.to_csv("cleaned_data.csv", index=False)

# Display the report in alphabetical category order.
print(f"Missing Values Filled: {missing_count}")
print("Category Averages:")
averages = df.groupby("category")["value"].mean().sort_index()
for category, average in averages.items():
    print(f"{category}: {average:.2f}")
