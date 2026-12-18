"""Ripassone (refresher) CLI mode for French verbs.

Reads all rules, categories, and verb tables from the shared data loaded from verbs.json.
"""


def _normalize(text):
    return " ".join(text.strip().lower().split())


def print_header(title):
    line = "=" * 72
    print(f"\n{line}")
    print(f"  {title}")
    print(line)


def print_tense_rule(data, tense):
    rule = data["tense_rules"][tense]
    print_header(rule["title"])
    print(f"When to use: {rule['usage']}\n")
    print("How to form it:")
    for line in rule["formation"]:
        print(f"  {line}")
    print("\nKey tips & exceptions:")
    for tip in rule["tips"]:
        print(f"  - {tip}")


def get_verb_tag(data, verb):
    for category, verb_list in data["categories"].items():
        if verb in verb_list:
            return category
    return "Other"


def print_verb_table(data, verb):
    verb_data = data["verbs"][verb]
    persons = data["persons"]
    tag = get_verb_tag(data, verb)
    print_header(f"VERB: {verb.upper()}  [{tag}]")

    preferred_order = [
        "present",
        "imparfait",
        "passe compose",
        "futur simple",
        "conditionnel",
        "subjonctif",
    ]
    ordered_tenses = [t for t in preferred_order if t in verb_data] + [
        t for t in data["tenses"] if t not in preferred_order and t in verb_data
    ]
    groups = [ordered_tenses[i : i + 3] for i in range(0, len(ordered_tenses), 3)]
    for group in groups:
        header = f"{'person':<8}" + "".join(f"{t:<23}" for t in group)
        print(header)
        print("-" * len(header))
        for idx, person in enumerate(persons):
            row = f"{person:<8}" + "".join(f"{verb_data[t][idx]:<23}" for t in group)
            print(row)
        print()


def print_quick_reference(data):
    print_header("QUICK REFERENCE: ALL VERBS (AUX, PAST PART., FUTUR, PRESENT, SUBJONCTIF)")
    header = (
        f"{'Verb':<13}{'Aux':<7}{'Past Part.':<12}{'Futur/Cond':<13}"
        f"{'Present (je / nous / ils)':<36}{'Subjonctif (je / nous)'}"
    )
    print(header)
    print("-" * len(header))
    for verb, verb_data in data["verbs"].items():
        pc_je = verb_data["passe compose"][0]
        aux = "etre" if pc_je.startswith("je suis ") else "avoir"
        past_part = pc_je.split()[-1]
        fut_je = verb_data["futur simple"][0]
        fut_word = fut_je.split()[-1] if " " in fut_je else fut_je[2:]
        fut_stem = fut_word[:-2] + "-"
        pres_sample = f"{verb_data['present'][0]} / {verb_data['present'][3]} / {verb_data['present'][5]}"
        subj_sample = (
            f"{verb_data['subjonctif'][0]} / {verb_data['subjonctif'][3]}"
            if "subjonctif" in verb_data
            else ""
        )
        print(f"{verb:<13}{aux:<7}{past_part:<12}{fut_stem:<13}{pres_sample:<36}{subj_sample}")
    print()


def pause_or_quit(prompt="Press Enter to continue (or type 'q' to go back): "):
    try:
        ans = input(prompt).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    return ans != "q"


def ripassone_rules_menu(data):
    tenses = data["tenses"]
    while True:
        print_header("RIPASSONE - TENSE RULES")
        for idx, tense in enumerate(tenses, start=1):
            print(f"  {idx}. {tense}")
        print(f"  {len(tenses) + 1}. Read all tense rules in order")
        print("  0. Back")

        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if choice == "0" or choice.lower() == "q":
            return
        elif choice == str(len(tenses) + 1):
            for idx, tense in enumerate(tenses):
                print_tense_rule(data, tense)
                if idx < len(tenses) - 1:
                    if not pause_or_quit("\nPress Enter for next tense (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("\nEnd of tense rules. Press Enter to return: ")
        elif choice.isdigit() and 1 <= int(choice) <= len(tenses):
            print_tense_rule(data, tenses[int(choice) - 1])
            pause_or_quit("\nPress Enter to return: ")
        else:
            print("Invalid choice. Please enter a number from the menu.")


def ripassone_verbs_menu(data):
    verb_list = list(data["verbs"].keys())
    categories = list(data["categories"].items())
    while True:
        print_header("RIPASSONE - VERB TABLES")
        for idx, (category, cat_verbs) in enumerate(categories, start=1):
            print(f"  {idx}. Browse category: {category} ({', '.join(cat_verbs)})")
        print(f"  {len(categories) + 1}. Look up a specific verb by name")
        print(f"  {len(categories) + 2}. Browse all {len(verb_list)} verbs one by one")
        print("  0. Back")

        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if choice == "0" or choice.lower() == "q":
            return
        elif choice.isdigit() and 1 <= int(choice) <= len(categories):
            _, cat_verbs = categories[int(choice) - 1]
            for idx, verb in enumerate(cat_verbs):
                print_verb_table(data, verb)
                if idx < len(cat_verbs) - 1:
                    if not pause_or_quit("Press Enter for next verb (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("End of category. Press Enter to return: ")
        elif choice == str(len(categories) + 1):
            print("\nAvailable verbs:", ", ".join(verb_list))
            try:
                query = _normalize(input("Enter verb name (or 'q' to cancel): "))
            except (EOFError, KeyboardInterrupt):
                print()
                return
            if query == "q":
                continue
            if query in data["verbs"]:
                print_verb_table(data, query)
                pause_or_quit("Press Enter to return: ")
            else:
                print(f"Verb '{query}' not found in the list.")
        elif choice == str(len(categories) + 2):
            for idx, verb in enumerate(verb_list, start=1):
                print(f"\n[{idx}/{len(verb_list)}]")
                print_verb_table(data, verb)
                if idx < len(verb_list):
                    if not pause_or_quit("Press Enter for next verb (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("End of verb list. Press Enter to return: ")
        else:
            print("Invalid choice. Please enter a number from the menu.")


def ripassone_guided(data):
    print_header("GUIDED RIPASSONE - FULL REFRESHER")
    print(f"Part 1: Tense rules (all {len(data['tenses'])} tenses)")
    print("Part 2: Quick reference table of all verbs")
    print("Part 3: Conjugation tables by verb group")
    if not pause_or_quit("\nPress Enter to start (or 'q' to cancel): "):
        return

    for tense in data["tenses"]:
        print_tense_rule(data, tense)
        if not pause_or_quit("\nPress Enter to continue (or 'q' to exit Ripassone): "):
            return

    print_quick_reference(data)
    if not pause_or_quit("Press Enter to review verb tables by group (or 'q' to exit): "):
        return

    for category, cat_verbs in data["categories"].items():
        print_header(f"GROUP: {category}")
        print("Verbs in this group:", ", ".join(cat_verbs))
        if not pause_or_quit("\nPress Enter to see these verbs (or 'q' to exit): "):
            return
        for verb in cat_verbs:
            print_verb_table(data, verb)
            if not pause_or_quit("Press Enter for next verb (or 'q' to exit): "):
                return

    print("\nRipassone complete! You are ready for the Conjugation Game.")


def ripassone_mode(data):
    while True:
        print_header("RIPASSONE MODE (FRENCH VERBS REFRESHER)")
        print("  1. Guided Full Ripassone (rules -> summary table -> all verbs)")
        print("  2. Tense Rules & Endings Cheat Sheet")
        print(f"  3. Quick Reference Table (all {len(data['verbs'])} verbs at a glance)")
        print("  4. Browse / Look Up Verb Conjugation Tables")
        print("  0. Back to Main Menu")

        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if choice == "1":
            ripassone_guided(data)
        elif choice == "2":
            ripassone_rules_menu(data)
        elif choice == "3":
            print_quick_reference(data)
            pause_or_quit("Press Enter to return: ")
        elif choice == "4":
            ripassone_verbs_menu(data)
        elif choice == "0" or choice.lower() == "q":
            return
        else:
            print("Invalid choice. Please enter 0-4.")
