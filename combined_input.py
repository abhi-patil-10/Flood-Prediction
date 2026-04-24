# combined_input.py

from rainfall import get_rainfall_data
from weather import get_weather_data
from water_level import get_water_level_data

import os


# -----------------------------------
# HISTORY FILE
# -----------------------------------

HISTORY_FILE = "level_history.txt"


# -----------------------------------
# SAVE LEVEL HISTORY
# -----------------------------------

def save_level_history(current_level):

    with open(HISTORY_FILE, "a") as f:
        f.write(f"{current_level}\n")


# -----------------------------------
# GET PREVIOUS LEVEL
# -----------------------------------

def get_previous_level():

    if not os.path.exists(HISTORY_FILE):
        return None

    with open(HISTORY_FILE, "r") as f:

        lines = f.readlines()

        if len(lines) < 2:
            return None

        return float(lines[-2].strip())


# -----------------------------------
# DETECT TREND
# -----------------------------------

def detect_trend(current_level, previous_level):

    if previous_level is None:
        return "NO DATA"

    level_change = current_level - previous_level

    if level_change > 0.2:
        return "RISING FAST"

    elif level_change > 0:
        return "RISING"

    elif level_change < 0:
        return "FALLING"

    else:
        return "STABLE"


# -----------------------------------
# CALCULATE FLOOD RISK
# -----------------------------------

def calculate_flood_risk(

    Rainfall_24hr,
    Rainfall_48hr,
    Rainfall_72hr,
    current_level,
    danger_level

):

    if danger_level == 0:
        return "UNKNOWN", 0.0, 0.0

    # Level Ratio
    level_ratio = current_level / danger_level

    # Weighted Rainfall
    rainfall_total = (

        Rainfall_24hr * 0.5 +
        Rainfall_48hr * 0.3 +
        Rainfall_72hr * 0.2

    )

    # Risk Logic
    if (

        level_ratio >= 0.95
        or
        rainfall_total >= 220

    ):

        risk = "HIGH RISK"

    elif (

        level_ratio >= 0.80
        or
        rainfall_total >= 120

    ):

        risk = "MODERATE RISK"

    else:

        risk = "LOW RISK"

    return risk, level_ratio, rainfall_total


# -----------------------------------
# WARNING MESSAGE
# -----------------------------------

def risk_message(risk, trend):

    if risk == "HIGH RISK":

        if trend == "RISING FAST":
            return "⚠ Water rising fast. Prepare to move to safe place."

        return "⚠ Water near danger level. Stay alert."

    elif risk == "MODERATE RISK":

        return "Monitor situation closely."

    else:

        return "Situation currently safe."


# -----------------------------------
# FETCH DATA
# -----------------------------------

# Rainfall
Rainfall_24hr, Rainfall_48hr, Rainfall_72hr = get_rainfall_data()

# Weather
humidity, pressure, temp, wind_speed = get_weather_data()

# Water Level
current_level, danger_level, data_time = get_water_level_data()


# -----------------------------------
# CONVERT TO FLOAT (ONLY ONCE)
# -----------------------------------

Rainfall_24hr = float(Rainfall_24hr)
Rainfall_48hr = float(Rainfall_48hr)
Rainfall_72hr = float(Rainfall_72hr)

humidity = float(humidity)
temp = float(temp)

current_level = float(current_level)
danger_level = float(danger_level)


# -----------------------------------
# TREND CALCULATION
# -----------------------------------

previous_level = get_previous_level()

trend = detect_trend(
    current_level,
    previous_level
)

save_level_history(current_level)


# -----------------------------------
# RISK CALCULATION
# -----------------------------------

risk, level_ratio, rainfall_total = calculate_flood_risk(

    Rainfall_24hr,
    Rainfall_48hr,
    Rainfall_72hr,
    current_level,
    danger_level

)


# -----------------------------------
# DISTANCE TO DANGER
# -----------------------------------

distance_to_danger = (

    danger_level -
    current_level

)


# -----------------------------------
# WARNING MESSAGE
# -----------------------------------

message = risk_message(
    risk,
    trend
)


# -----------------------------------
# DISPLAY OUTPUT
# -----------------------------------

print("\n========== FLOOD STATUS ==========\n")

print(f"Time: {data_time}")

print("\n--- Water Level ---")

print(f"Current Level: {round(current_level, 2)}")

print(f"Danger Level: {round(danger_level, 2)}")

print(
    f"Distance to Danger: {round(distance_to_danger, 2)}"
)

print(
    f"Level Ratio: {round(level_ratio, 2)}"
)

print(
    f"Trend: {trend}"
)


print("\n--- Rainfall ---")

print(
    f"24hr Rainfall: {round(Rainfall_24hr, 2)} mm"
)

print(
    f"48hr Rainfall: {round(Rainfall_48hr, 2)} mm"
)

print(
    f"72hr Rainfall: {round(Rainfall_72hr, 2)} mm"
)

print(
    f"Weighted Rainfall: {round(rainfall_total, 2)} mm"
)


print("\n--- Weather ---")

print(
    f"Temperature: {round(temp, 2)} °C"
)

print(
    f"Humidity: {round(humidity, 2)} %"
)


print("\n==================================")

print(
    f"\nFLOOD RISK LEVEL: {risk}"
)

print(
    f"\n{message}"
)

print("\n==================================\n")