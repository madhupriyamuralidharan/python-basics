temperature = 10  # 35 #20
if temperature > 30:
    print("Its warm")
    print("Drink water")
elif temperature == 20:
    print("Its chilly")
    print("wear a jacket")
else:
    print("Its cold, Stay indoors")
print("Done")

age = 22
if age >= 18:
    message = "Eligible"
else:
    message = "Not Eligible"
print(message)

# or single line expression
message = "Eligible" if age >= 18 else "Not Eligible"
print(message)

# Conditional operators and, or, not

high_income = False
good_credit = True
student = True

if high_income and good_credit:
    print("Eligible")
elif not student:
    print("Income not available")
elif (high_income or student) and good_credit:
    print("Eligible for student loan")
else:
    print("Not Eligible")

# logical operators are short circuits
if high_income and good_credit and not student:
    print("LO: Eligible")
if high_income or good_credit or not student:
    print("LO: Not eligible")

# if age >= 18 and age < 65:chaining comparison operator, below line is same
if 18 <= age < 65:
    print("Age is valid")

if "bag" > "apple" and "bag" > "cat":
    print("b")
else:
    print("c")
