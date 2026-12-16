# Prompt until a valid whole number is entered
while True:
    raw_input = input("Enter a whole number: ").strip()

    try:
        number = int(raw_input)

        if number < 0:
            print("Invalid input: Please enter zero or a positive whole number.\n")
            continue

        break

    except ValueError:
        print("Invalid input: Please enter digits only (e.g., 25).\n")

print("\n=== Result ===")
print(f"Entered Number : {number}")
print(f"Double Value   : {number * 2}")