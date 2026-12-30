import random

import prompt

from brain_games.even import is_even


def play_even_game():
    print('Welcome to the Brain Games!')
    name = prompt.string('May I have your name? ')
    print(f'Hello, {name}!')

    print(
        'Answer "yes" if the number is even, '
        'otherwise answer "no".'
    )

    for _ in range(3):
        number = random.randint(1, 100)
        print(f'Question: {number}')

        correct_answer = 'yes' if is_even(number) else 'no'
        answer = prompt.string('Your answer: ')

        if answer == correct_answer:
            print('Correct!')
        else:
            print(
                f"'{answer}' is the wrong answer ;(. "
                f"The correct answer was '{correct_answer}'."
            )
            print(f"Let's try again, {name}!")
            return

    print(f'Congratulations, {name}!')
