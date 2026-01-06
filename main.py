import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --------------------------------
# STEP 1: Load and clean dataset
# --------------------------------
df = pd.read_csv("dataset.csv")

# Fix column names (remove leading spaces)
df.columns = df.columns.str.strip()
print("Cleaned columns:", df.columns.tolist())
print(df.head())

# --------------------------------
# STEP 2: Data preparation
# --------------------------------
# Convert Date to datetime and extract Year
df['Date'] = pd.to_datetime(df['Date'])
df['Year'] = df['Year'] = df['Date'].dt.year

# Remove missing values
df = df.dropna()
print(f"Dataset shape after cleaning: {df.shape}")

# --------------------------------
# STEP 3: Unemployment trend plot
# --------------------------------
plt.figure(figsize=(12, 6))
sns.lineplot(data=df, x='Year', y='Estimated Unemployment Rate (%)', hue='Region')
plt.title("Unemployment Rate Trend by Region (2019-2022)")
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True, alpha=0.3)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# --------------------------------
# STEP 4: COVID-19 impact (2020+)
# --------------------------------
covid_df = df[df['Year'] >= 2020]

plt.figure(figsize=(12, 6))
sns.lineplot(data=covid_df, x='Year', y='Estimated Unemployment Rate (%)', 
             hue='Region', marker='o', markersize=6)
plt.title("COVID-19 Impact on Unemployment Rate by Region")
plt.xlabel("Year")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True, alpha=0.3)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# --------------------------------
# STEP 5: Summary statistics
# --------------------------------
print("\n=== SUMMARY STATISTICS ===")
print(df.groupby('Year')['Estimated Unemployment Rate (%)'].agg(['mean', 'max']).round(2))
print(f"\nOverall Mean Unemployment: {df['Estimated Unemployment Rate (%)'].mean():.2f}%")
print(f"COVID Period (2020+) Mean: {covid_df['Estimated Unemployment Rate (%)'].mean():.2f}%")
