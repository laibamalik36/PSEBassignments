# Collect and normalize user input
name = input("Enter your name: ").strip().title()
cleaned_age = input("Enter your age: ").strip()

# Validate and convert age safely
if cleaned_age.isdigit():
    age = int(cleaned_age)

    if 0 <= age <= 120:
        next_year_age = age + 1

        print("\n=== User Summary ===")
        print(f"Name           : {name or 'Guest'}")
        print(f"Current Age    : {age}")
        print(f"Next Year Age  : {next_year_age}")
    else:
        print("Invalid input: Please enter a realistic age between 0 and 120.")
else:
    print("Invalid input: Please enter age as a whole number (e.g., 20).")