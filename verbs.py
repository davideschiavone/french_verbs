import json
import random
from pathlib import Path

DATA_PATH = Path(__file__).with_name("verbs.json")


def load_data(path=DATA_PATH):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


DATA = load_data()
verbs = DATA["verbs"]
persons = DATA["persons"]
tenses = DATA["tenses"]


def normalize_input(text):
    return " ".join(text.strip().lower().split())


def generate_question_deck(data=DATA):
    deck = []
    for verb in data["verbs"]:
        for tense in data["tenses"]:
            for idx, person in enumerate(data["persons"]):
                deck.append({
                    "verb": verb,
                    "tense": tense,
                    "person": person,
                    "answer": data["verbs"][verb][tense][idx],
                })
    random.shuffle(deck)
    return deck


def reinsert_question(deck, question):
    """Re-insert a missed question within the next 1-10 cards for spaced practice."""
    if not deck:
        deck.append(question)
        return
    window = min(10, len(deck))
    offset = random.randint(1, window)
    insert_pos = max(0, len(deck) - offset)
    deck.insert(insert_pos, question)


def conjugation_game(data=DATA):
    score = 0
    errors = 0
    questions = 0
    deck = generate_question_deck(data)

    print("\nLittle French Verb Conjugation Game! -- Type 'STOP' to return to the menu.")
    while True:
        if not deck:
            print(f"You completed the deck with a score of {score}. Congratulations!")
            print(f"You made {errors} errors out of {questions} questions.")
            deck = generate_question_deck(data)
            score = 0
            errors = 0
            questions = 0
            print("Deck reloaded.")

        print(f"\nQuestions remaining in the deck: {len(deck)}")
        q = deck.pop()
        try:
            raw_guess = input(
                f"Conjugate '{q['verb']}' for the person '{q['person']}' in the tense '{q['tense']}'. Answer? "
            )
        except (EOFError, KeyboardInterrupt):
            print(f"\nYou ended the game with a score of {score} ({errors} errors out of {questions} questions).")
            break

        guess = normalize_input(raw_guess)
        if guess == "stop":
            print(f"You ended the game with a score of {score} ({errors} errors out of {questions} questions).")
            break

        questions += 1
        if guess == normalize_input(q["answer"]):
            score += 1
            print(f"Correct answer! Score: {score}")
        else:
            score -= 1
            errors += 1
            print(f"Wrong! The correct answer is: {q['answer']}. Score: {score}")
            reinsert_question(deck, q)


def main():
    from ripassone import ripassone_mode

    while True:
        print("\n=== FRENCH VERBS TRAINER ===")
        print("  1. Conjugation Game (quiz)")
        print("  2. Ripassone (rules & verb tables refresher)")
        print("  0. Quit")

        try:
            choice = input("\nChoose a mode: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAu revoir!")
            break

        if choice == "1":
            conjugation_game(DATA)
        elif choice == "2":
            ripassone_mode(DATA)
        elif choice == "0" or choice.lower() in ("q", "quit", "stop"):
            print("Au revoir!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 0.")


if __name__ == "__main__":
    main()
