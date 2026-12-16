# For loop: iterate over a fixed sequence of numbers
print("=== Countdown / Number Sequence ===")
for number in range(1, 6):
    print(f"Step {number}")

# While loop: repeat while a condition remains True
print("\n=== Retry Attempts ===")
attempts = 1
max_attempts = 3

while attempts <= max_attempts:
    print(f"Attempt {attempts} of {max_attempts}")
    attempts += 1