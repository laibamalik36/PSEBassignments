# Student profile details and data types
name = "Ali"          # str: text
age = 20              # int: whole number
height = 5.6          # float: decimal number
is_student = True     # bool: logical state (True / False)

# Display profile information
print("=== Student Profile ===")
print(f"Name       : {name}")
print(f"Age        : {age}")
print(f"Height     : {height}")
print(f"Is Student : {is_student}")

# Display inferred data types
print("\n=== Data Types ===")
print(f"name       -> {type(name).__name__}")
print(f"age        -> {type(age).__name__}")
print(f"height     -> {type(height).__name__}")
print(f"is_student -> {type(is_student).__name__}")