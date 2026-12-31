import random

MIN_NUMBER = 1
MAX_NUMBER = 100


def get_gcd(number1, number2):
    while number2 != 0:
        remainder = number1 % number2
        number1 = number2
        number2 = remainder

    return number1


def get_round():
    number1 = random.randint(MIN_NUMBER, MAX_NUMBER)
    number2 = random.randint(MIN_NUMBER, MAX_NUMBER)

    question = f'{number1} {number2}'
    correct_answer = str(get_gcd(number1, number2))

    return question, correct_answer
