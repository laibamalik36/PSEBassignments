# List: mutable (elements can be added, updated, or removed)
fruits = ["apple", "banana", "mango"]
fruits.append("orange")
fruits[1] = "kiwi"

# Tuple: immutable (fixed collection of elements)
colors = ("red", "green", "blue")

print("=== List (Mutable) ===")
print(f"All fruits  : {', '.join(fruits)}")
print(f"First fruit : {fruits[0]}")
print(f"Total items : {len(fruits)}")

print("\n=== Tuple (Immutable) ===")
print(f"All colors  : {', '.join(colors)}")
print(f"First color : {colors[0]}")
print(f"Total items : {len(colors)}")