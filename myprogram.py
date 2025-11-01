def classify_numbers(numbers):
    for num in numbers:
        if num < 0:
            print(f"{num} is negative")
        elif num == 0:
            print("Zero")
        else:
            print(f"{num} is positive")

# Call the function
classify_numbers([-3, 0, 2, 5])
for num in range(-2, 3):
    if num < 0:
        print(f"{num} is negative")
    elif num == 0:
        print("Zero")
    else:
        print(f"{num} is positive")
numbers = [1, 2, 3, 4, 5]

for num in numbers:
    if num % 2 == 0:
        print(f"{num} is even")
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")
def calculate_price(size, extra_cheese):
    if size == "small":
        price = 8
    elif size == "medium":
        price = 10
    elif size == "large":
        price = 12
    else:
        print("Invalid size selected.")
        return 0

    if extra_cheese:
        price += 2

    return price

# List of orders
orders = [
    {"size": "small", "extra_cheese": True},
    {"size": "medium", "extra_cheese": False},
    {"size": "large", "extra_cheese": True},
    {"size": "extra large", "extra_cheese": True}  # Invalid size
]

# Process each order
for order in orders:
    size = order["size"]
    cheese = order["extra_cheese"]
    cost = calculate_price(size, cheese)
    if cost > 0:
        print(f"{size.title()} pizza with{' extra cheese' if cheese else ' no extra cheese'}: ${cost}")
    else:
        print(f"Could not process order for size: {size}")
