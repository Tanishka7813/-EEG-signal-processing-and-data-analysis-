import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/s00.csv", header=None)


# Show the shape of the dataset
print("Shape:", df.shape)

# Display column names
print("\nColumns:")
print(df.columns)

# Show the first 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check for duplicate rows
print("\nDuplicate Rows:", df.duplicated().sum())

# Basic statistics
print("\nStatistics:")
print(df.describe())

# controls workflow
# its entrypoint of eeg signal processing project
#  Workflow:
# 1. Load EEG data
# 2. Preprocess EEG signal
# 3. Visualize signal
# 4. Extract features
# 5. Perform analysis
# 6. Save plots and results

