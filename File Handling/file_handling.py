import pandas as pd

data = pd.read_csv("StudentsPer.csv")

print(data.head())

# Display all column names
print(data.columns)

# Display number of rows and columns
print(data.shape)