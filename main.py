# Ask how many calculations to do
count = int(input("How many problems do you have? "))

for i in range(count):
    base = int(input("Enter the base number: "))
    power = int(input("Enter the exponent: "))
    print(f"Result: {base ** power}")