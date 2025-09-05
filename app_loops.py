for number in range(3):
    print("Sending a message", number + 1, (number + 1) * ".")

for number in range(1, 4):
    print("Sending a message", number, number * ".")

for number in range(1, 10, 2):  # 1 -> start number; 10-> Stop number; 2-> increment each time
    print("Sending a message", number, number * ".")

successful = True
for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:  # executes only if the for loop is not terminated early
    print("Attempted three times and failed")

for x in range(5):
    for y in range(3):
        print(f"({x},{y})")

print(type(5))  # primitive object
print(type(range(5)))  # Iterable, its a complex object

for x in "Python":
    print(x)

for x in [1, 2, 3, 5, 6]:
    print(x)

number = 100
while number > 0:
    print(number)
    number //= 2

command = ""
while command.lower() != "quit":  # doesnt stop until quit is typed
    command = input(">")
    print("ECHO", command)

# infinite loops
while True:
    comma = input(">")
    print("ECHO", comma)
    if command.lower() == "quit":
        break

for even_numbers in range(2, 10, 2):
    print(even_numbers)
print("We have 4 even numbers")

count = 0
for even_numbers in range(1, 10):
    if even_numbers % 2 == 0:
        print(even_numbers)
        count += 1
print(f"We have {count} even numbers")
