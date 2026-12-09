num1 = random.randint(1, 20)
num2 = random.randint(1, 20)

operation = random.choice(["+", "-", "*"])

if operation == "+":
    answer = num1 + num2
elif operation == "-":
    answer = num1 - num2
else:
    answer = num1 * num2

print("Is this true or false?")
print(f"{num1} {operation} {num2} = {answer}")