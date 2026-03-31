# create tuples
fruits = ("apple", "banana", "cherry")
numbers = (10, 20, 30)

# print the tuples
print("Fruits tuple:", fruits)
print("Numbers tuple:", numbers)

# access items
print("\nFirst fruit:", fruits[0])
print("Second fruit:", fruits[1])

print("Last number:", numbers[2])

# loop through tuple
print("\nAll fruits:")
for fruit in fruits:
    print(fruit)

# simple calculation with tuple
total = numbers[0] + numbers[1] + numbers[2]
print("\nTotal of numbers:", total)

# single item tuple
one_item = ("apple",)
print("\nSingle item tuple:", one_item)