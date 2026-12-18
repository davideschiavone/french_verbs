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
    cleaned = text.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u02bc": "'", "`": "'"}))
    return " ".join(cleaned.strip().lower().split())


def strip_subjonctif_que(norm_text):
    if norm_text.startswith("que "):
        return norm_text[4:]
    if norm_text.startswith("qu'"):
        return norm_text[3:]
    return norm_text


def is_correct_answer(raw_guess, question):
    guess = normalize_input(raw_guess)
    expected = normalize_input(question["answer"])
    if guess == expected:
        return True
    if question["tense"] == "subjonctif":
        return guess == strip_subjonctif_que(expected)
    return False


def get_specific_verb_note(data, question):
    verb = question["verb"]
    tense = question["tense"]
    rule = data["tense_rules"].get(tense, {})
    verb_notes = rule.get("verb_notes", {})
    if verb in verb_notes:
        return verb_notes[verb]

    v = data["verbs"][verb]
    if tense == "imparfait":
        return f"'{verb}' is regular here: from '{v['present'][3]}' -> drop -ons, add imparfait ending."
    if tense == "passe compose":
        pp = v["passe compose"][2].split()[-1]
        return f"'{verb}' uses regular avoir + past participle '{pp}'."
    if tense in ("futur simple", "conditionnel"):
        fut_je = v["futur simple"][0]
        fut_word = fut_je.split()[-1] if " " in fut_je else fut_je[2:]
        fut_stem = fut_word[:-2] + "-"
        return f"'{verb}' uses regular stem '{fut_stem}' + {tense} ending."
    if tense == "subjonctif":
        return f"'{verb}' follows the regular rule from '{v['present'][5]}' (boot) and '{v['present'][3]}' (nous/vous)."
    if tense == "present":
        group = "-ir" if verb.endswith("ir") else "-er"
        return f"'{verb}' follows regular {group} present endings."
    return ""


def generate_question_deck(data=DATA, selected_tenses=None):
    active_tenses = selected_tenses if selected_tenses else data["tenses"]
    deck = []
    for verb in data["verbs"]:
        for tense in active_tenses:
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


def select_tenses_menu(data=DATA):
    all_tenses = data["tenses"]
    while True:
        print("\nSelect tenses (temps) to practice:")
        print("  a. All tenses (default)")
        for idx, tense in enumerate(all_tenses, start=1):
            print(f"  {idx}. {tense}")
        print("  0. Back to Main Menu")

        try:
            raw = input("\nEnter numbers separated by commas/spaces (e.g. 1,2 or 4), or press Enter for all: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return None

        if not raw or raw.lower() in ("a", "all"):
            return list(all_tenses)
        if raw == "0" or raw.lower() in ("q", "quit", "back"):
            return None

        tokens = [tok.strip().lower() for tok in raw.replace(",", " ").split() if tok.strip()]
        chosen = []
        valid = True
        # Also allow matching by tense name if typed directly
        by_comma = [part.strip().lower() for part in raw.split(",") if part.strip()]
        if all(part in all_tenses for part in by_comma):
            for part in by_comma:
                if part not in chosen:
                    chosen.append(part)
            return chosen

        for tok in tokens:
            if tok.isdigit() and 1 <= int(tok) <= len(all_tenses):
                t = all_tenses[int(tok) - 1]
                if t not in chosen:
                    chosen.append(t)
            elif tok in all_tenses:
                if tok not in chosen:
                    chosen.append(tok)
            else:
                valid = False
                break

        if valid and chosen:
            return chosen
        print(f"Invalid selection. Enter numbers from 1 to {len(all_tenses)} (e.g. 1,2), 'a' for all, or 0 to go back.")


def conjugation_game(data=DATA, selected_tenses=None):
    if selected_tenses is None:
        selected_tenses = select_tenses_menu(data)
        if not selected_tenses:
            return

    score = 0
    errors = 0
    questions = 0
    deck = generate_question_deck(data, selected_tenses)

    print(f"\nLittle French Verb Conjugation Game! Active temps: {', '.join(selected_tenses)}")
    print("Type 'STOP' to return to the menu.")
    while True:
        if not deck:
            print(f"You completed the deck with a score of {score}. Congratulations!")
            print(f"You made {errors} errors out of {questions} questions.")
            deck = generate_question_deck(data, selected_tenses)
            score = 0
            errors = 0
            questions = 0
            print("Deck reloaded.")

        print(f"\nQuestions remaining in the deck: {len(deck)}")
        q = deck.pop()
        subj_hint = " [with or without 'que']" if q["tense"] == "subjonctif" else ""
        try:
            raw_guess = input(
                f"Conjugate '{q['verb']}' for the person '{q['person']}' in the tense '{q['tense']}'{subj_hint}. Answer? "
            )
        except (EOFError, KeyboardInterrupt):
            print(f"\nYou ended the game with a score of {score} ({errors} errors out of {questions} questions).")
            break

        guess = normalize_input(raw_guess)
        if guess == "stop":
            print(f"You ended the game with a score of {score} ({errors} errors out of {questions} questions).")
            break
        if not guess:
            deck.append(q)
            continue

        questions += 1
        if is_correct_answer(raw_guess, q):
            score += 1
            print(f"Correct! {q['answer']}  (Score: {score})")
        else:
            score -= 1
            errors += 1
            rule = data["tense_rules"][q["tense"]]
            recap = rule.get("recap", " ".join(rule["formation"]))
            verb_note = get_specific_verb_note(data, q)
            print("Wrong!")
            print(f"  You wrote: {raw_guess.strip()}")
            print(f"  Correct:   {q['answer']}")
            print(f"  Rule recap ({q['tense']}): {recap}")
            if verb_note:
                print(f"  Note ({q['verb']}): {verb_note}")
            print(f"  Score: {score}")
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
