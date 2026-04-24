import pandas as pd

# df = pd.read_csv("flood_risk_dataset_india.csv")

# df = df[ [

#     "Rainfall (mm)",
#     "Temperature (°C)",
#     "Humidity (%)",
#     "Water Level (m)",
#     "Flood Occurred"

# ]]

# df.rename(columns={

#     "Rainfall (mm)": "Rainfall_24hr",
#     "Temperature (°C)": "temp",
#     "Humidity (%)": "humidity",
#     "Water Level (m)": "current_level",
#     "Flood Occurred": "flood"

# }, inplace=True)
# # print(df.columns)
# # print(df.head())

# df["Rainfall_48hr"] = (
#     df["Rainfall_24hr"]
#     .rolling(2)
#     .sum()
# )

# df["Rainfall_72hr"] = (
#     df["Rainfall_24hr"]
#     .rolling(3)
#     .sum()
# )

# df.dropna(inplace=True)
# # print(df.columns)

# df.to_csv(
#     "processed_flood_data.csv",
#     index=False
# )

# df = pd.read_csv("processed_flood_data.csv")
# print(df["current_level"].min())
# print(df["current_level"].max())
import pandas as pd

df = pd.read_csv("flood_risk_dataset_india.csv")

flooded = df[df["Flood Occurred"] == 1]

print(
    flooded["Water Level (m)"].mean()
)

print(
    flooded["Water Level (m)"].max()
)

print(df["Rainfall (mm)"].describe())

print("Dataset ready")