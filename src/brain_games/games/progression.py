import random

FIRST_INDEX = 0
LAST_INDEX_OFFSET = 1
MIN_START = 1
MAX_START = 20
MIN_STEP = 1
MAX_STEP = 10
MIN_LENGTH = 5
MAX_LENGTH = 10


def get_progression(start, step, length):
    progression = []

    for index in range(length):
        number = start + index * step
        progression.append(number)

    return progression


def get_round():
    start = random.randint(MIN_START, MAX_START)
    step = random.randint(MIN_STEP, MAX_STEP)
    length = random.randint(MIN_LENGTH, MAX_LENGTH)

    progression = get_progression(start, step, length)

    hidden_index = random.randint(
        FIRST_INDEX,
        length - LAST_INDEX_OFFSET
    )
    correct_answer = str(progression[hidden_index])

    question = ''

    for index in range(length):
        if index == hidden_index:
            question += '..'
        else:
            question += str(progression[index])

        if index != length - LAST_INDEX_OFFSET:
            question += ' '

    return question, correct_answer
