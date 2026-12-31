import random


def get_gcd(number1, number2):
    while number2 != 0:
        remainder = number1 % number2
        number1 = number2
        number2 = remainder

    return number1


def get_round():
    number1 = random.randint(1, 100)
    number2 = random.randint(1, 100)

    question = f'{number1} {number2}'
    correct_answer = str(get_gcd(number1, number2))

    return question, correct_answer
