def greet(first_name, last_name):
    print(f"Hi {first_name} {last_name}")
    print("Welcome aboard")


greet("Madhu", "Murali")
greet("Aniruth", "Gokul")


def get_greeting(name):
    return f"Hi {name}"


message = get_greeting("Maddi")
print(get_greeting("Maddi"))
file = open("content.txt", "w")
file.write(message)


def increment(number, by):
    return number + by


print(increment(2, 1))


def increment_default(number, by=1):
    return number + by


print(increment_default(2))
print(increment_default(2, 5))


def multiply(x, y):
    print(x * y)


multiply(2, 3)


def multiply_collection(*numbers):
    total = 1
    for number in numbers:
        total *= number
        print(number)
    return total


print(multiply_collection(2, 3, 4, 5))
