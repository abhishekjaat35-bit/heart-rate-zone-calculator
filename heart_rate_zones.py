# ==========================================
# Heart Rate Zone Calculator
# Sports Science Python Project - Day 5
# Author: Abhishek Tomar
# ==========================================

print("=" * 55)
print("           HEART RATE ZONE CALCULATOR")
print("=" * 55)

# ------------------------------------------
# Athlete Information
# ------------------------------------------

name = input("Enter athlete name: ")
age = int(input("Enter athlete age: "))

# ------------------------------------------
# Maximum Heart Rate
# Formula: 220 - Age
# ------------------------------------------

max_hr = 220 - age

print("\n" + "=" * 55)
print("ATHLETE INFORMATION")
print("=" * 55)

print(f"Athlete Name : {name}")
print(f"Age          : {age}")
print(f"Estimated Max HR : {max_hr} bpm")

# ------------------------------------------
# Heart Rate Zones
# ------------------------------------------

zones = [
    ("Zone 1 - Recovery", 0.50, 0.60),
    ("Zone 2 - Aerobic", 0.60, 0.70),
    ("Zone 3 - Tempo", 0.70, 0.80),
    ("Zone 4 - Threshold", 0.80, 0.90),
    ("Zone 5 - High Intensity", 0.90, 1.00)
]

print("\n" + "=" * 75)
print("HEART RATE TRAINING ZONES")
print("=" * 75)

print(f"{'Zone':<25} {'Intensity':<15} {'Heart Rate':<20}")
print("-" * 75)

for zone_name, lower, upper in zones:

    lower_hr = round(max_hr * lower)
    upper_hr = round(max_hr * upper)

    intensity = f"{lower*100:.0f}-{upper*100:.0f}%"

    print(
        f"{zone_name:<25} "
        f"{intensity:<15} "
        f"{lower_hr}-{upper_hr} bpm"
    )

# ------------------------------------------
# Current Heart Rate Analysis
# ------------------------------------------

print("\n" + "=" * 55)

current_hr = int(input("Enter current heart rate (bpm): "))

print("\n" + "=" * 55)
print("CURRENT HEART RATE ANALYSIS")
print("=" * 55)

print(f"Current Heart Rate : {current_hr} bpm")
print(f"Maximum Heart Rate : {max_hr} bpm")

percentage = (current_hr / max_hr) * 100

print(f"Percentage of Max HR : {percentage:.1f}%")

# ------------------------------------------
# Determine Training Zone
# ------------------------------------------

if percentage < 50:
    current_zone = "Below Zone 1"

elif percentage < 60:
    current_zone = "Zone 1 - Recovery"

elif percentage < 70:
    current_zone = "Zone 2 - Aerobic"

elif percentage < 80:
    current_zone = "Zone 3 - Tempo"

elif percentage < 90:
    current_zone = "Zone 4 - Threshold"

elif percentage <= 100:
    current_zone = "Zone 5 - High Intensity"

else:
    current_zone = "Above Estimated Maximum HR"

print(f"Current Training Zone : {current_zone}")

# ------------------------------------------
# Final Message
# ------------------------------------------

print("\n" + "=" * 55)
print("Train Smart • Monitor Intensity • Recover Well")
print("=" * 55)