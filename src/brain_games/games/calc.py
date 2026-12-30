import random


def get_round():
    number1 = random.randint(1, 25)
    number2 = random.randint(1, 25)
    operator = random.choice(['+', '-', '*'])

    if operator == '+':
        result = number1 + number2
    elif operator == '-':
        result = number1 - number2
    else:
        result = number1 * number2

    question = f'{number1} {operator} {number2}'

    return question, str(result)
