import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv(r"C:\Users\dell\Downloads\Verified_Dataset.csv")

# =========================================================
# Convert Time Columns
# =========================================================

df['Arrival_time'] = pd.to_datetime(
    df['Arrival_time'],
    format='%H:%M:%S',
    errors='coerce'
)

df['Departure_Time'] = pd.to_datetime(
    df['Departure_Time'],
    format='%H:%M:%S',
    errors='coerce'
)

# =========================================================
# Calculate Journey Duration
# =========================================================

# Sort data
df = df.sort_values(by=['Train_No', 'SN'])

# First departure & last arrival
start_time = df.groupby('Train_No').first()['Departure_Time']
end_time = df.groupby('Train_No').last()['Arrival_time']

# Journey duration
journey_duration = end_time - start_time

# Handle overnight journeys
journey_duration = journey_duration.apply(
    lambda x: x + pd.Timedelta(days=1)
    if pd.notnull(x) and x.total_seconds() < 0
    else x
)

# Convert duration into hours
journey_hours = journey_duration.dt.total_seconds() / 3600

# =========================================================
# Route Classification
# =========================================================

# Maximum distance for each train
route_distance = df.groupby('Train_No')['Distance'].max()

# Route category function
def classify_route(distance):
    if distance < 300:
        return 'Short Route'
    elif distance < 800:
        return 'Medium Route'
    else:
        return 'Long Route'

route_type = route_distance.apply(classify_route)

# =========================================================
# Create Final Analysis DataFrame
# =========================================================

analysis_df = pd.DataFrame({
    'Journey_Hours': journey_hours,
    'Distance': route_distance,
    'Route_Type': route_type
})

# =========================================================
# Task 4.1: Average Journey Duration by Route Type
# =========================================================

avg_duration = analysis_df.groupby('Route_Type')['Journey_Hours'].mean()

print("\n========== Average Journey Duration ==========")
print(avg_duration)

# =========================================================
# Task 4.2: Identify High-Traffic Stations
# =========================================================

station_traffic = df.groupby('Station_Name')['Train_No'].nunique()

# Sort descending
station_traffic = station_traffic.sort_values(ascending=False)

print("\n========== Top 10 High-Traffic Stations ==========")
print(station_traffic.head(10))

# =========================================================
# Task 4.3: Visualizations
# =========================================================

sns.set(style="whitegrid")

# ---------------------------------------------------------
# Visualization 1: Average Journey Duration
# ---------------------------------------------------------

plt.figure(figsize=(8,5))

sns.barplot(
    x=avg_duration.index,
    y=avg_duration.values,
    palette='viridis'
)

plt.title("Average Journey Duration by Route Type")
plt.xlabel("Route Type")
plt.ylabel("Average Duration (Hours)")

plt.show()

# ---------------------------------------------------------
# Visualization 2: Top 10 High-Traffic Stations
# ---------------------------------------------------------

top10 = station_traffic.head(10)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top10.values,
    y=top10.index,
    palette='magma'
)

plt.title("Top 10 High-Traffic Stations")
plt.xlabel("Number of Trains")
plt.ylabel("Station Name")

plt.show()

# =========================================================
# Task 4.4: Key Observations
# =========================================================

print("\n========== Key Observations ==========")

print("1. Long routes generally have the highest average journey duration.")

print("2. Short routes have the lowest travel time and usually cover nearby regions.")

print("3. High-traffic stations act as major railway hubs with many train connections.")

print("4. Medium and long routes contribute most to overall railway traffic.")

print("5. Journey duration increases with route distance.")
