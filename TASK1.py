import pandas as pd

df = pd.read_csv(r"C:\Users\dell\Downloads\Dataset1.csv")

# Task 1.1 (Total Records & Attributes)

# Total rows and columns
print("Dataset Shape:", df.shape)

# Total records
print("Total Records:", df.shape[0])

# Total attributes
print("Total Attributes:", df.shape[1])

# Column names
print("\nColumns:")
print(df.columns)

# Dataset info
print("\nDataset Info:")
print(df.info())

# Task 1.2: List all trains with starting & ending stations


# Sort data by Train_No and SN
df_sorted = df.sort_values(by=['Train_No', 'SN'])

# Get starting station of each train
start_station = df_sorted.groupby('Train_No').first()['Station_Name']

# Get ending station of each train
end_station = df_sorted.groupby('Train_No').last()['Station_Name']

# Combine into one dataframe
train_routes = pd.DataFrame({
    'Starting_Station': start_station,
    'Ending_Station': end_station
})

print("\n       Train Routes        ")
print(train_routes)

# Task 1.3:Count stations/stops for each train


stopsPertrain = df.groupby('Train_No')['Station_Name'].count()

print("\n========== Number of Stops Per Train ==========")
print(stopsPertrain)

# Task 1.4: Identify trains with maximum & minimum stops


# Maximum stops
max_stops = stopsPertrain.max()
train_max =stopsPertrain.idxmax()

# Minimum stops
min_stops = stopsPertrain.min()
train_min = stopsPertrain.idxmin()

print("\n= Train with Maximum Stops =")
print(f"Train No: {train_max}")
print(f"Total Stops: {max_stops}")

print("\n= Train with Minimum Stops =")
print(f"Train No: {train_min}")
print(f"Total Stops: {min_stops}")



