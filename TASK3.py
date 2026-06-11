import pandas as pd

df = pd.read_csv(r"C:\Users\dell\Downloads\Dataset1.csv")

print("Original Dataset Shape:", df.shape)


# Task 3.1: Handle Missing Schedule Values

# Check missing values
print("\n========== Missing Values ==========")
print(df.isnull().sum())

# Fill missing arrival/departure times with '00:00:00'
df['Arrival_time'] = df['Arrival_time'].fillna('00:00:00')
df['Departure_Time'] = df['Departure_Time'].fillna('00:00:00')


print("\nMissing values handled successfully.")

# Task 3.2: Remove Duplicate Train Records

# Count duplicates
duplicates = df.duplicated().sum()

print("\nTotal Duplicate Records:", duplicates)

# Remove duplicates
df = df.drop_duplicates()

print("Dataset Shape After Removing Duplicates:", df.shape)


# Task 3.3: Verify Correct Station Order in Each Route


# Sort by Train Number and Serial Number (SN)
df = df.sort_values(by=['Train_No', 'SN'])

# Function to verify increasing station order
def check_station_order(group):
    return group['SN'].is_monotonic_increasing

# Apply validation
route_validation = df.groupby('Train_No').apply(check_station_order)

# Separate valid and invalid routes
valid_routes = route_validation[route_validation == True]
invalid_routes = route_validation[route_validation == False]

print("\n========== Route Validation ==========")
print("Valid Routes:", len(valid_routes))
print("Invalid Routes:", len(invalid_routes))

# Show invalid train numbers if any
if len(invalid_routes) > 0:
    print("\nInvalid Train Routes:")
    print(invalid_routes)


# Task 3.4: Save the Verified Dataset

# Save cleaned dataset
output_path = r"C:\Users\dell\Downloads\Verified_Dataset.csv"

df.to_csv(output_path, index=False)

print("\nVerified dataset saved successfully.")
print("Saved Location:", output_path)