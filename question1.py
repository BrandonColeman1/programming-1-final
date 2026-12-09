
# Question 1 – Timed True/False Math Check
# AI Disclosure: I used AI assistance to understand and draft this code.

import random
import time

attempted = 0
correct = 0
too_slow = 0

while True:
    num1 = random.randint(1, 20)
    num2 = random.randint(1, 20)

    operator = random.choice(["+", "-", "*"])

    if operator == "+":
        answer = num1 + num2
    elif operator == "-":
        answer = num1 - num2
    else:
        answer = num1 * num2

    # Make the proposed answer right or wrong
    if random.choice([True, False]):
        proposed_answer = answer
    else:
        proposed_answer = answer + random.randint(1, 10)

    print("\nIs this true or false?")
    print(f"{num1} {operator} {num2} = {proposed_answer}")

    start_time = time.time()
    user_answer = input("Type t, f, or done: ").lower()
    elapsed_time = time.time() - start_time

    if user_answer == "done":
        break

    if user_answer not in ["t", "f"]:
        print("Invalid input. Please type t or f.")
        continue

    attempted += 1

    if elapsed_time > 3:
        too_slow += 1
        print(f"Too slow! You took {elapsed_time:.1f} seconds.")
        continue

    statement_is_true = proposed_answer == answer

    if (user_answer == "t" and statement_is_true) or (
        user_answer == "f" and not statement_is_true
    ):
        correct += 1
        print(f"Correct! You took {elapsed_time:.1f} seconds.")
    else:
        print(f"Incorrect. You took {elapsed_time:.1f} seconds.")
        print(
            f"{num1} {operator} {num2} is actually {answer}, "
            f"so the statement was {'true' if statement_is_true else 'false'}."
        )

print("\nTotal attempted:", attempted)
print("Correct:", correct)
print("Too slow:", too_slow)

if attempted > 0:
    percentage = (correct / attempted) * 100
else:
    percentage = 0

print(f"Percentage correct: {percentage:.1f}%")
