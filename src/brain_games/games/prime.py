import random

MIN_NUMBER = 1
MAX_NUMBER = 100
FIRST_PRIME_NUMBER = 2


def is_prime(number):
    if number < FIRST_PRIME_NUMBER:
        return False

    for divider in range(FIRST_PRIME_NUMBER, number):
        if number % divider == 0:
            return False

    return True


def get_round():
    number = random.randint(MIN_NUMBER, MAX_NUMBER)

    question = str(number)
    correct_answer = 'yes' if is_prime(number) else 'no'

    return question, correct_answer
