import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load only first 100000 rows
df = pd.read_csv("US_Accidents_March23.csv", nrows=100000)

print(df.head())

# Count weather conditions
weather_counts = df['Weather_Condition'].value_counts().head(10)

print("\nTop Weather Conditions:")
print(weather_counts)

# Plot graph
plt.figure(figsize=(10,5))
sns.barplot(
    x=weather_counts.index,
    y=weather_counts.values
)

plt.xticks(rotation=45)
plt.title("Accidents by Weather Condition")
plt.xlabel("Weather Condition")
plt.ylabel("Number of Accidents")

plt.tight_layout()
plt.savefig("accident_by_weather.png")
plt.show()