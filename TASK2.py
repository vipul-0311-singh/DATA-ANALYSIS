import pandas as pd

df = pd.read_csv(r"C:\Users\dell\Downloads\Dataset1.csv")


#Task 2.1: Standardize schedule fields (arrival & departure times)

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

print("\nStandardized Time Columns")
print(df[['Arrival_time', 'Departure_Time']].head())


# Task 2.2: Compute total journey duration for each train


# Sort dataset
df = df.sort_values(by=['Train_No', 'SN'])

# First departure time of each train
start_time = df.groupby('Train_No').first()['Departure_Time']

# Last arrival time of each train
end_time = df.groupby('Train_No').last()['Arrival_time']

# Compute duration
journey_duration = end_time - start_time

# Handle negative durations (crossing midnight)
journey_duration = journey_duration.apply(
    lambda x: x + pd.Timedelta(days=1)
    if pd.notnull(x) and x.total_seconds() < 0
    else x
)
journey_df = pd.DataFrame({
    'Start_Time': start_time,
    'End_Time': end_time,
    'Journey_Duration': journey_duration
})

print("\n========== Journey Duration ==========")
print(journey_df.head())

# Task 2.3: Classify routes as Short / Medium / Long


# Maximum distance for each train
route_distance = df.groupby('Train_No')['Distance'].max()

# Classification function
def classify_route(distance):
    if distance < 300:
        return 'Short Route'
    elif distance < 800:
        return 'Medium Route'
    else:
        return 'Long Route'

route_category = route_distance.apply(classify_route)


route_df = pd.DataFrame({
    'Total_Distance': route_distance,
    'Route_Category': route_category
})

print("\n========== Route Classification ==========")
print(route_df.head())

# Task 2.4: Station-wise train frequency counts
# =========================================================

# Count number of trains stopping at each station
station_frequency = df.groupby('Station_Name')['Train_No'].nunique()

# Sort descending
station_frequency = station_frequency.sort_values(ascending=False)

print("\n========== Station-wise Train Frequency ==========")
print(station_frequency.head(20))



