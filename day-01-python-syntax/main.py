"""Day 01: Python syntax basics."""

# Printing
print("Day 1 of the 90-Day AI Challenge")

# Variables
name = "Arafat"
total_days = 90
current_day = 1

# f-strings
print(f"{name} is on day {current_day} of {total_days}.")

# Arithmetic
days_left = total_days - current_day
progress = current_day / total_days * 100
print(f"Days left: {days_left}")
print(f"Progress: {progress:.1f}%")

# Indentation defines blocks
if days_left > 0:
    print("Keep going.")
else:
    print("Challenge complete.")
