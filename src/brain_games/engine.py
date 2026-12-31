import prompt

from brain_games.cli import welcome_user

ROUNDS_COUNT = 3


def run_game(game, rules):
    name = welcome_user()
    print(rules)

    for _ in range(ROUNDS_COUNT):
        question, correct_answer = game.get_round()

        print(f'Question: {question}')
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
