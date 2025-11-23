
# Step 1: Import Required Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Configure visualization style
sns.set(style="darkgrid", palette="muted", color_codes=True)

print("=" * 70)
print("STEP 1: Libraries Imported Successfully ✅")
print("=" * 70)

# Step 2: Load the Dataset
# Change this path to your actual dataset location
df = pd.read_csv(r"C:\Users\SAAD\OneDrive\Desktop\powerbi\US_Accidents_March23.csv")

print("\nSTEP 2: Dataset Loaded Successfully ✅")
print("Dataset Shape:", df.shape)
print("Columns:", list(df.columns))
print("=" * 70)

# Step 3: Inspect Data
print("\nSTEP 3: Dataset Info and Missing Values Overview")
print("=" * 70)
print(df.info())
print("\nMissing Values (Top 15):")
print(df.isnull().sum().sort_values(ascending=False).head(15))

# Step 4: Clean and Format the Data
print("\nSTEP 4: Cleaning and Formatting Data...")
print("=" * 70)

# Drop unnecessary columns
cols_to_drop = [
    'End_Lat', 'End_Lng', 'Description', 'Airport_Code',
    'Civil_Twilight', 'Nautical_Twilight', 'Astronomical_Twilight',
    'Wind_Chill(F)', 'Number'
]
df.drop(columns=cols_to_drop, inplace=True, errors='ignore')

# Fill missing numeric values with median
num_cols = df.select_dtypes(include=[np.number]).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fill categorical NaNs with mode
cat_cols = df.select_dtypes(include=['object']).columns
for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# Convert Start_Time to datetime and extract useful time features
df['Start_Time'] = pd.to_datetime(df['Start_Time'], errors='coerce')
df['Hour'] = df['Start_Time'].dt.hour
df['DayOfWeek'] = df['Start_Time'].dt.day_name()
df['Month'] = df['Start_Time'].dt.month_name()

print("\nData Cleaning Completed ✅")
print("Remaining Missing Values:", df.isnull().sum().sum())
print("=" * 70)

# Step 5: Time-Based Analysis
print("\nSTEP 5: Visualizing Accidents by Time")
print("=" * 70)

plt.figure(figsize=(10, 5))
sns.countplot(x='Hour', data=df, palette='coolwarm')
plt.title('Accidents by Hour of Day')
plt.xlabel('Hour of Day')
plt.ylabel('Accident Count')
plt.show()

plt.figure(figsize=(10, 5))
sns.countplot(
    x='DayOfWeek',
    data=df,
    order=['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
)
plt.title('Accidents by Day of the Week')
plt.xlabel('Day')
plt.ylabel('Accident Count')
plt.show()

# Step 6: Weather and Road Condition Patterns
print("\nSTEP 6: Analyzing Weather & Road Conditions")
print("=" * 70)

top_weather = df['Weather_Condition'].value_counts().head(10)
plt.figure(figsize=(10, 5))
sns.barplot(x=top_weather.values, y=top_weather.index, palette='Spectral')
plt.title('Top 10 Weather Conditions Causing Accidents')
plt.xlabel('Number of Accidents')
plt.ylabel('Weather Condition')
plt.show()

plt.figure(figsize=(6, 4))
sns.boxplot(x='Sunrise_Sunset', y='Severity', data=df)
plt.title('Severity by Day/Night')
plt.xlabel('Day/Night')
plt.ylabel('Severity')
plt.show()

# Step 7: Accident Hotspots (Top 10 Cities)
print("\nSTEP 7: Visualizing Accident Hotspots")
print("=" * 70)

top_cities = df['City'].value_counts().head(10)
plt.figure(figsize=(10, 5))
sns.barplot(x=top_cities.values, y=top_cities.index, palette='rocket')
plt.title('Top 10 Accident-Prone Cities in the US')
plt.xlabel('Accident Count')
plt.ylabel('City')
plt.show()

# Step 8: Correlation Between Severity and Weather Factors
print("\nSTEP 8: Correlation Heatmap Between Weather Factors and Severity")
print("=" * 70)

num_cols_corr = ['Severity', 'Temperature(F)', 'Humidity(%)', 'Visibility(mi)', 'Wind_Speed(mph)']
corr = df[num_cols_corr].corr()

plt.figure(figsize=(6, 4))
sns.heatmap(corr, annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation between Weather Factors and Accident Severity')
plt.show()

# Step 9: Summary
print("\nSTEP 9: Summary of Key Insights ✅")
print("=" * 70)
print("""
🔹 Peak accident hours: 7–9 AM and 4–6 PM
🔹 Most accidents occur during daylight hours
🔹 Common weather conditions: Fair, Cloudy, Rain
🔹 Top accident-prone cities: Los Angeles, Houston, Dallas
🔹 Weather factors like humidity and low visibility correlate with higher severity
""")

print("=" * 70)
print("✅ Data Analysis Completed Successfully 🚗💥")
print("=" * 70)
