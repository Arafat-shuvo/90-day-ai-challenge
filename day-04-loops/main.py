"""Day 04: Loops."""

# for loop with range
for i in range(1, 6):
    print(i, end=" ")
print()

# Loop over a list with enumerate
topics = ["syntax", "data types", "conditions", "loops"]
for day, topic in enumerate(topics, start=1):
    print(f"Day {day}: {topic}")

# while loop
count = 3
while count > 0:
    print(count, end=" ")
    count -= 1
print("Go!")

# continue and break
for n in range(1, 10):
    if n % 2 == 0:
        continue
    if n > 7:
        break
    print(n, end=" ")
print()

# Nested loop
for a in range(2, 4):
    for b in range(1, 4):
        print(f"{a}x{b}={a * b}", end="  ")
    print()
