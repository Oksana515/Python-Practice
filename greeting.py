name = input("What is your name? ")
age = 0
while True:
    try:
        age = int(input("How old are you? "))
        break
    except ValueError:
        print("Please enter a valid number.")

color = input("What is your favourite color? ")

print(f"\nHello {name}! Next year, you will be {age + 1} years old.")
print(f"I hope that your favourite color will be {color}.")