import random


def is_prime(number):
    if number < 2:
        return False

    for divider in range(2, number):
        if number % divider == 0:
            return False

    return True


def get_round():
    number = random.randint(1, 100)

    question = str(number)
    correct_answer = 'yes' if is_prime(number) else 'no'

    return question, correct_answer
