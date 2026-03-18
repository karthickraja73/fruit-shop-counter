fruits = []

n = int(input("How many fruits do you want to add? "))

for i in range(n):
    name = input(f"Enter name of fruit {i+1}: ").strip()
    price = float(input(f"Enter price of {name}: "))
    quantity = int(input(f"Enter quantity of {name}: "))
    fruit = (name, price, quantity)
    fruits.append(fruit)

print("\nFruit Shop Inventory:")
for fruit in fruits:
    print(f"{fruit[0]} - Price: ${fruit[1]}, Quantity: {fruit[2]}")

fruit_to_check = input("\nEnter a fruit name to check its price: ").strip()
found = False
for fruit in fruits:
    if fruit[0].lower() == fruit_to_check.lower():
        print(f"{fruit[0]} costs ${fruit[1]} each and we have {fruit[2]} in stock.")
        found = True
        break
if not found:
    print(f"{fruit_to_check} is not available.")

total = 0
for fruit in fruits:
    total += fruit[1] * fruit[2]

print(f"\nTotal stock value: ${total}")