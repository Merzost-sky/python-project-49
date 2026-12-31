import random


def get_progression(start, step, length):
    progression = []

    for index in range(length):
        number = start + index * step
        progression.append(number)

    return progression


def get_round():
    start = random.randint(1, 20)
    step = random.randint(1, 10)
    length = random.randint(5, 10)

    progression = get_progression(start, step, length)

    hidden_index = random.randint(0, length - 1)
    correct_answer = str(progression[hidden_index])

    question = ''

    for index in range(length):
        if index == hidden_index:
            question += '..'
        else:
            question += str(progression[index])

        if index != length - 1:
            question += ' '

    return question, correct_answer
