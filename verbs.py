import random

verbs = {
    "etre": {
        "present": ["je suis", "tu es", "il est", "nous sommes", "vous etes", "ils sont"],
        "futur simple": ["je serai", "tu seras", "il sera", "nous serons", "vous serez", "ils seront"],
        "passe compose": ["j'ai ete", "tu as ete", "il a ete", "nous avons ete", "vous avez ete", "ils ont ete"],
        "imparfait": ["j'etais", "tu etais", "il etait", "nous etions", "vous etiez", "ils etaient"],
        "conditionnel": ["je serais", "tu serais", "il serait", "nous serions", "vous seriez", "ils seraient"]
    },
    "avoir": {
        "present": ["j'ai", "tu as", "il a", "nous avons", "vous avez", "ils ont"],
        "futur simple": ["j'aurai", "tu auras", "il aura", "nous aurons", "vous aurez", "ils auront"],
        "passe compose": ["j'ai eu", "tu as eu", "il a eu", "nous avons eu", "vous avez eu", "ils ont eu"],
        "imparfait": ["j'avais", "tu avais", "il avait", "nous avions", "vous aviez", "ils avaient"],
        "conditionnel": ["j'aurais", "tu aurais", "il aurait", "nous aurions", "vous auriez", "ils auraient"]
    },
    "aller": {
        "present": ["je vais", "tu vas", "il va", "nous allons", "vous allez", "ils vont"],
        "futur simple": ["j'irai", "tu iras", "il ira", "nous irons", "vous irez", "ils iront"],
        "passe compose": ["je suis alle", "tu es alle", "il est alle", "nous sommes alles", "vous etes alles", "ils sont alles"],
        "imparfait": ["j'allais", "tu allais", "il allait", "nous allions", "vous alliez", "ils allaient"],
        "conditionnel": ["j'irais", "tu irais", "il irait", "nous irions", "vous iriez", "ils iraient"]
    },
    "venir": {
        "present": ["je viens", "tu viens", "il vient", "nous venons", "vous venez", "ils viennent"],
        "futur simple": ["je viendrai", "tu viendras", "il viendra", "nous viendrons", "vous viendrez", "ils viendront"],
        "passe compose": ["je suis venu", "tu es venu", "il est venu", "nous sommes venus", "vous etes venus", "ils sont venus"],
        "imparfait": ["je venais", "tu venais", "il venait", "nous venions", "vous veniez", "ils venaient"],
        "conditionnel": ["je viendrais", "tu viendrais", "il viendrait", "nous viendrions", "vous viendriez", "ils viendraient"]
    },
    "prendre": {
        "present": ["je prends", "tu prends", "il prend", "nous prenons", "vous prenez", "ils prennent"],
        "futur simple": ["je prendrai", "tu prendras", "il prendra", "nous prendrons", "vous prendrez", "ils prendront"],
        "passe compose": ["j'ai pris", "tu as pris", "il a pris", "nous avons pris", "vous avez pris", "ils ont pris"],
        "imparfait": ["je prenais", "tu prenais", "il prenait", "nous prenions", "vous preniez", "ils prenaient"],
        "conditionnel": ["je prendrais", "tu prendrais", "il prendrait", "nous prendrions", "vous prendriez", "ils prendraient"]
    },
    "partir": {
        "present": ["je pars", "tu pars", "il part", "nous partons", "vous partez", "ils partent"],
        "futur simple": ["je partirai", "tu partiras", "il partira", "nous partirons", "vous partirez", "ils partiront"],
        "passe compose": ["je suis parti", "tu es parti", "il est parti", "nous sommes partis", "vous etes partis", "ils sont partis"],
        "imparfait": ["je partais", "tu partais", "il partait", "nous partions", "vous partiez", "ils partaient"],
        "conditionnel": ["je partirais", "tu partirais", "il partirait", "nous partirions", "vous partiriez", "ils partiraient"]
    },
    "voir": {
        "present": ["je vois", "tu vois", "il voit", "nous voyons", "vous voyez", "ils voient"],
        "futur simple": ["je verrai", "tu verras", "il verra", "nous verrons", "vous verrez", "ils verront"],
        "passe compose": ["j'ai vu", "tu as vu", "il a vu", "nous avons vu", "vous avez vu", "ils ont vu"],
        "imparfait": ["je voyais", "tu voyais", "il voyait", "nous voyions", "vous voyiez", "ils voyaient"],
        "conditionnel": ["je verrais", "tu verrais", "il verrait", "nous verrions", "vous verriez", "ils verraient"]
    },
    "faire": {
        "present": ["je fais", "tu fais", "il fait", "nous faisons", "vous faites", "ils font"],
        "futur simple": ["je ferai", "tu feras", "il fera", "nous ferons", "vous ferez", "ils feront"],
        "passe compose": ["j'ai fait", "tu as fait", "il a fait", "nous avons fait", "vous avez fait", "ils ont fait"],
        "imparfait": ["je faisais", "tu faisais", "il faisait", "nous faisions", "vous faisiez", "ils faisaient"],
        "conditionnel": ["je ferais", "tu ferais", "il ferait", "nous ferions", "vous feriez", "ils feraient"]
    },
    "dire": {
        "present": ["je dis", "tu dis", "il dit", "nous disons", "vous dites", "ils disent"],
        "futur simple": ["je dirai", "tu diras", "il dira", "nous dirons", "vous direz", "ils diront"],
        "passe compose": ["j'ai dit", "tu as dit", "il a dit", "nous avons dit", "vous avez dit", "ils ont dit"],
        "imparfait": ["je disais", "tu disais", "il disait", "nous disions", "vous disiez", "ils disaient"],
        "conditionnel": ["je dirais", "tu dirais", "il dirait", "nous dirions", "vous diriez", "ils diraient"]
    },
    "pouvoir": {
        "present": ["je peux", "tu peux", "il peut", "nous pouvons", "vous pouvez", "ils peuvent"],
        "futur simple": ["je pourrai", "tu pourras", "il pourra", "nous pourrons", "vous pourrez", "ils pourront"],
        "passe compose": ["j'ai pu", "tu as pu", "il a pu", "nous avons pu", "vous avez pu", "ils ont pu"],
        "imparfait": ["je pouvais", "tu pouvais", "il pouvait", "nous pouvions", "vous pouviez", "ils pouvaient"],
        "conditionnel": ["je pourrais", "tu pourrais", "il pourrait", "nous pourrions", "vous pourriez", "ils pourraient"]
    },
    "vouloir": {
        "present": ["je veux", "tu veux", "il veut", "nous voulons", "vous voulez", "ils veulent"],
        "futur simple": ["je voudrai", "tu voudras", "il voudra", "nous voudrons", "vous voudrez", "ils voudront"],
        "passe compose": ["j'ai voulu", "tu as voulu", "il a voulu", "nous avons voulu", "vous avez voulu", "ils ont voulu"],
        "imparfait": ["je voulais", "tu voulais", "il voulait", "nous voulions", "vous vouliez", "ils voulaient"],
        "conditionnel": ["je voudrais", "tu voudrais", "il voudrait", "nous voudrions", "vous voudriez", "ils voudraient"]
    },
    "savoir": {
        "present": ["je sais", "tu sais", "il sait", "nous savons", "vous savez", "ils savent"],
        "futur simple": ["je saurai", "tu sauras", "il saura", "nous saurons", "vous saurez", "ils sauront"],
        "passe compose": ["j'ai su", "tu as su", "il a su", "nous avons su", "vous avez su", "ils ont su"],
        "imparfait": ["je savais", "tu savais", "il savait", "nous savions", "vous saviez", "ils savaient"],
        "conditionnel": ["je saurais", "tu saurais", "il saurait", "nous saurions", "vous sauriez", "ils sauraient"]
    },
    "rentrer": {
        "present": ["je rentre", "tu rentres", "il rentre", "nous rentrons", "vous rentrez", "ils rentrent"],
        "futur simple": ["je rentrerai", "tu rentreras", "il rentrera", "nous rentrerons", "vous rentrerez", "ils rentreront"],
        "passe compose": ["je suis rentre", "tu es rentre", "il est rentre", "nous sommes rentres", "vous etes rentres", "ils sont rentres"],
        "imparfait": ["je rentrais", "tu rentrais", "il rentrait", "nous rentrions", "vous rentriez", "ils rentraient"],
        "conditionnel": ["je rentrerais", "tu rentrerais", "il rentrerait", "nous rentrerions", "vous rentreriez", "ils rentreraient"]
    },
    "manger": {
        "present": ["je mange", "tu manges", "il mange", "nous mangeons", "vous mangez", "ils mangent"],
        "futur simple": ["je mangerai", "tu mangeras", "il mangera", "nous mangerons", "vous mangerez", "ils mangeront"],
        "passe compose": ["j'ai mange", "tu as mange", "il a mange", "nous avons mange", "vous avez mange", "ils ont mange"],
        "imparfait": ["je mangeais", "tu mangeais", "il mangeait", "nous mangions", "vous mangiez", "ils mangeaient"],
        "conditionnel": ["je mangerais", "tu mangerais", "il mangerait", "nous mangerions", "vous mangeriez", "ils mangeraient"]
    },
    "aimer": {
        "present": ["j'aime", "tu aimes", "il aime", "nous aimons", "vous aimez", "ils aiment"],
        "futur simple": ["j'aimerai", "tu aimeras", "il aimera", "nous aimerons", "vous aimerez", "ils aimeront"],
        "passe compose": ["j'ai aime", "tu as aime", "il a aime", "nous avons aime", "vous avez aime", "ils ont aime"],
        "imparfait": ["j'aimais", "tu aimais", "il aimait", "nous aimions", "vous aimiez", "ils aimaient"],
        "conditionnel": ["j'aimerais", "tu aimerais", "il aimerait", "nous aimerions", "vous aimeriez", "ils aimeraient"]
    },
    "finir": {
        "present": ["je finis", "tu finis", "il finit", "nous finissons", "vous finissez", "ils finissent"],
        "futur simple": ["je finirai", "tu finiras", "il finira", "nous finirons", "vous finirez", "ils finiront"],
        "passe compose": ["j'ai fini", "tu as fini", "il a fini", "nous avons fini", "vous avez fini", "ils ont fini"],
        "imparfait": ["je finissais", "tu finissais", "il finissait", "nous finissions", "vous finissiez", "ils finissaient"],
        "conditionnel": ["je finirais", "tu finirais", "il finirait", "nous finirions", "vous finiriez", "ils finiraient"]
    },
    "devoir": {
        "present": ["je dois", "tu dois", "il doit", "nous devons", "vous devez", "ils doivent"],
        "futur simple": ["je devrai", "tu devras", "il devra", "nous devrons", "vous devrez", "ils devront"],
        "passe compose": ["j'ai du", "tu as du", "il a du", "nous avons du", "vous avez du", "ils ont du"],
        "imparfait": ["je devais", "tu devais", "il devait", "nous devions", "vous deviez", "ils devaient"],
        "conditionnel": ["je devrais", "tu devrais", "il devrait", "nous devrions", "vous devriez", "ils devraient"]
    },
    "regarder": {
        "present": ["je regarde", "tu regardes", "il regarde", "nous regardons", "vous regardez", "ils regardent"],
        "futur simple": ["je regarderai", "tu regarderas", "il regardera", "nous regarderons", "vous regarderez", "ils regarderont"],
        "passe compose": ["j'ai regarde", "tu as regarde", "il a regarde", "nous avons regarde", "vous avez regarde", "ils ont regarde"],
        "imparfait": ["je regardais", "tu regardais", "il regardait", "nous regardions", "vous regardiez", "ils regardaient"],
        "conditionnel": ["je regarderais", "tu regarderais", "il regarderait", "nous regarderions", "vous regarderiez", "ils regarderaient"]
    },
    "ecouter": {
        "present": ["j'ecoute", "tu ecoutes", "il ecoute", "nous ecoutons", "vous ecoutez", "ils ecoutent"],
        "futur simple": ["j'ecouterai", "tu ecouteras", "il ecoutera", "nous ecouterons", "vous ecouterez", "ils ecouteront"],
        "passe compose": ["j'ai ecoute", "tu as ecoute", "il a ecoute", "nous avons ecoute", "vous avez ecoute", "ils ont ecoute"],
        "imparfait": ["j'ecoutais", "tu ecoutais", "il ecoutait", "nous ecoutions", "vous ecoutiez", "ils ecoutaient"],
        "conditionnel": ["j'ecouterais", "tu ecouterais", "il ecouterait", "nous ecouterions", "vous ecouteriez", "ils ecouteraient"]
    },
    "donner": {
        "present": ["je donne", "tu donnes", "il donne", "nous donnons", "vous donnez", "ils donnent"],
        "futur simple": ["je donnerai", "tu donneras", "il donnera", "nous donnerons", "vous donnerez", "ils donneront"],
        "passe compose": ["j'ai donne", "tu as donne", "il a donne", "nous avons donne", "vous avez donne", "ils ont donne"],
        "imparfait": ["je donnais", "tu donnais", "il donnait", "nous donnions", "vous donniez", "ils donnaient"],
        "conditionnel": ["je donnerais", "tu donnerais", "il donnerait", "nous donnerions", "vous donneriez", "ils donneraient"]
    },
    "chercher": {
        "present": ["je cherche", "tu cherches", "il cherche", "nous cherchons", "vous cherchez", "ils cherchent"],
        "futur simple": ["je chercherai", "tu chercheras", "il cherchera", "nous chercherons", "vous chercherez", "ils chercheront"],
        "passe compose": ["j'ai cherche", "tu as cherche", "il a cherche", "nous avons cherche", "vous avez cherche", "ils ont cherche"],
        "imparfait": ["je cherchais", "tu cherchais", "il cherchait", "nous cherchions", "vous cherchiez", "ils cherchaient"],
        "conditionnel": ["je chercherais", "tu chercherais", "il chercherait", "nous chercherions", "vous chercheriez", "ils chercheraient"]
    },
    "trouver": {
        "present": ["je trouve", "tu trouves", "il trouve", "nous trouvons", "vous trouvez", "ils trouvent"],
        "futur simple": ["je trouverai", "tu trouveras", "il trouvera", "nous trouverons", "vous trouverez", "ils trouveront"],
        "passe compose": ["j'ai trouve", "tu as trouve", "il a trouve", "nous avons trouve", "vous avez trouve", "ils ont trouve"],
        "imparfait": ["je trouvais", "tu trouvais", "il trouvait", "nous trouvions", "vous trouviez", "ils trouvaient"],
        "conditionnel": ["je trouverais", "tu trouverais", "il trouverait", "nous trouverions", "vous trouveriez", "ils trouveraient"]
    },
    "lire": {
        "present": ["je lis", "tu lis", "il lit", "nous lisons", "vous lisez", "ils lisent"],
        "futur simple": ["je lirai", "tu liras", "il lira", "nous lirons", "vous lirez", "ils liront"],
        "passe compose": ["j'ai lu", "tu as lu", "il a lu", "nous avons lu", "vous avez lu", "ils ont lu"],
        "imparfait": ["je lisais", "tu lisais", "il lisait", "nous lisions", "vous lisiez", "ils lisaient"],
        "conditionnel": ["je lirais", "tu lirais", "il lirait", "nous lirions", "vous liriez", "ils liraient"]
    },
    "ecrire": {
        "present": ["j'ecris", "tu ecris", "il ecrit", "nous ecrivons", "vous ecrivez", "ils ecrivent"],
        "futur simple": ["j'ecrirai", "tu ecriras", "il ecrira", "nous ecrirons", "vous ecrirez", "ils ecriront"],
        "passe compose": ["j'ai ecrit", "tu as ecrit", "il a ecrit", "nous avons ecrit", "vous avez ecrit", "ils ont ecrit"],
        "imparfait": ["j'ecrivais", "tu ecrivais", "il ecrivait", "nous ecrivions", "vous ecriviez", "ils ecrivaient"],
        "conditionnel": ["j'ecrirais", "tu ecrirais", "il ecrirait", "nous ecririons", "vous ecririez", "ils ecriraient"]
    },
    "comprendre": {
        "present": ["je comprends", "tu comprends", "il comprend", "nous comprenons", "vous comprenez", "ils comprennent"],
        "futur simple": ["je comprendrai", "tu comprendras", "il comprendra", "nous comprendrons", "vous comprendrez", "ils comprendront"],
        "passe compose": ["j'ai compris", "tu as compris", "il a compris", "nous avons compris", "vous avez compris", "ils ont compris"],
        "imparfait": ["je comprenais", "tu comprenais", "il comprenait", "nous comprenions", "vous compreniez", "ils comprenaient"],
        "conditionnel": ["je comprendrais", "tu comprendrais", "il comprendrait", "nous comprendrions", "vous comprendriez", "ils comprendraient"]
    },
    "croire": {
        "present": ["je crois", "tu crois", "il croit", "nous croyons", "vous croyez", "ils croient"],
        "futur simple": ["je croirai", "tu croiras", "il croira", "nous croirons", "vous croirez", "ils croiront"],
        "passe compose": ["j'ai cru", "tu as cru", "il a cru", "nous avons cru", "vous avez cru", "ils ont cru"],
        "imparfait": ["je croyais", "tu croyais", "il croyait", "nous croyions", "vous croyiez", "ils croyaient"],
        "conditionnel": ["je croirais", "tu croirais", "il croirait", "nous croirions", "vous croiriez", "ils croiraient"]
    },
    "mettre": {
        "present": ["je mets", "tu mets", "il met", "nous mettons", "vous mettez", "ils mettent"],
        "futur simple": ["je mettrai", "tu mettras", "il mettra", "nous mettrons", "vous mettrez", "ils mettront"],
        "passe compose": ["j'ai mis", "tu as mis", "il a mis", "nous avons mis", "vous avez mis", "ils ont mis"],
        "imparfait": ["je mettais", "tu mettais", "il mettait", "nous mettions", "vous mettiez", "ils mettaient"],
        "conditionnel": ["je mettrais", "tu mettrais", "il mettrait", "nous mettrions", "vous mettriez", "ils mettraient"]
    }
}

persons = ['je', 'tu', 'il', 'nous', 'vous', 'ils']
tenses = ['present', 'futur simple', 'passe compose', 'imparfait', 'conditionnel']

VERB_CATEGORIES = {
    "Auxiliaries": ["etre", "avoir"],
    "Etre in passe compose (movement)": ["aller", "venir", "partir", "rentrer"],
    "Regular -er": ["aimer", "regarder", "ecouter", "donner", "chercher", "trouver", "manger"],
    "Regular -ir": ["finir"],
    "Common irregulars": [
        "faire", "dire", "voir", "savoir", "pouvoir", "vouloir", "devoir",
        "prendre", "comprendre", "mettre", "lire", "ecrire", "croire"
    ],
}

TENSE_RULES = {
    "present": {
        "title": "PRESENT (Present tense)",
        "usage": "Actions happening now, habits, or general truths.",
        "formation": [
            "Regular -er (aimer, donner, regarder, ecouter, chercher, trouver, rentrer):",
            "  drop -er, add: -e, -es, -e, -ons, -ez, -ent",
            "  Note (-ger verbs like manger): keep 'e' before 'o' -> nous mangeons.",
            "Regular -ir (finir):",
            "  drop -ir, add: -is, -is, -it, -issons, -issez, -issent",
            "Elision: 'je' becomes \"j'\" before a vowel (j'ai, j'aime, j'ecoute, j'ecris).",
        ],
        "tips": [
            "Watch out for irregular 'vous' forms: vous etes, vous faites, vous dites.",
            "Watch out for irregular 'ils' forms: ils sont, ils ont, ils vont, ils font.",
            "Modal verbs (pouvoir, vouloir, devoir) change stem in singular vs nous/vous.",
        ],
    },
    "imparfait": {
        "title": "IMPARFAIT (Imperfect / ongoing past)",
        "usage": "Past habits ('used to'), ongoing actions ('was doing'), or descriptions.",
        "formation": [
            "Rule (works for almost EVERY verb in French!):",
            "  1. Take the 'nous' form of the present tense.",
            "  2. Drop '-ons' to get the stem.",
            "  3. Add: -ais, -ais, -ait, -ions, -iez, -aient.",
            "Examples: nous parlons -> parl- -> je parlais; nous finissons -> finiss- -> je finissais.",
        ],
        "tips": [
            "ONLY ONE irregular stem in the entire language: etre -> et- (j'etais, nous etions).",
            "For -ger verbs (manger): keep 'e' before 'a' (je mangeais, ils mangeaient), drop before 'i' (nous mangions, vous mangiez).",
            "Pronunciation tip: -ais, -ais, -ait, -aient all sound the same.",
        ],
    },
    "passe compose": {
        "title": "PASSE COMPOSE (Completed past)",
        "usage": "Specific completed actions in the past ('I did', 'I have done').",
        "formation": [
            "Structure: auxiliary (avoir or etre in present) + past participle.",
            "Regular past participles:",
            "  -er -> -e  (aimer -> aime, manger -> mange, regarder -> regarde)",
            "  -ir -> -i  (finir -> fini, partir -> parti)",
            "  -re -> -u  (general rule, though many common -re verbs are irregular)",
        ],
        "tips": [
            "Most verbs use 'avoir' (no agreement with the subject: nous avons mange).",
            "Verbs of movement/state use 'etre' and agree with the subject (+s for nous/vous/ils here).",
            "Verbs using 'etre' in this app: aller (alle), venir (venu), partir (parti), rentrer (rentre).",
            "Key irregular past participles: etre->ete, avoir->eu, faire->fait, dire->dit, ecrire->ecrit, prendre->pris, comprendre->compris, mettre->mis, voir->vu, pouvoir->pu, vouloir->voulu, savoir->su, devoir->du, lire->lu, croire->cru, venir->venu.",
        ],
    },
    "futur simple": {
        "title": "FUTUR SIMPLE (Simple future)",
        "usage": "Actions that will happen in the future ('I will do').",
        "formation": [
            "Structure: future stem + -ai, -as, -a, -ons, -ez, -ont",
            "  (Tip: the endings look just like 'avoir' in the present!)",
            "Regular -er and -ir: use the full infinitive as the stem (aimerai, finirai, partirai).",
            "Regular -re: drop the final '-e' from the infinitive (prendrai, mettrai, dirai, lirai, ecrirai, croirai).",
        ],
        "tips": [
            "All future stems end in 'r'!",
            "Irregular stems in this app:",
            "  etre -> ser-       avoir -> aur-      aller -> ir-       faire -> fer-",
            "  venir -> viendr-   voir -> verr-      pouvoir -> pourr-  vouloir -> voudr-",
            "  savoir -> saur-    devoir -> devr-",
        ],
    },
    "conditionnel": {
        "title": "CONDITIONNEL (Conditional / 'would')",
        "usage": "Polite requests ('je voudrais'), hypotheticals ('I would do'), or future-in-the-past.",
        "formation": [
            "The easiest shortcut in French:",
            "  Conditionnel = FUTUR SIMPLE stem + IMPARFAIT endings (-ais, -ais, -ait, -ions, -iez, -aient).",
            "Examples:",
            "  je serai (futur) -> je serais (conditionnel)",
            "  j'irai   (futur) -> j'irais   (conditionnel)",
            "  je voudrai       -> je voudrais ('I would like')",
        ],
        "tips": [
            "No new irregular stems to memorize! Every irregular stem is identical to futur simple.",
            "Watch the difference in 'je': futur ends in -ai (je ferai), conditionnel ends in -ais (je ferais).",
        ],
    },
}


def generate_question_deck():
    deck = []
    for verb in verbs:
        for tense in tenses:
            for idx, person in enumerate(persons):
                deck.append({
                    'verb': verb,
                    'tense': tense,
                    'person': person,
                    'answer': verbs[verb][tense][idx]
                })
    random.shuffle(deck)
    return deck


def normalize_input(text):
    return " ".join(text.strip().lower().split())


def reinsert_question(deck, question):
    """Re-insert a missed question a few cards ahead for spaced practice."""
    if not deck:
        deck.append(question)
        return
    # deck.pop() draws from the end, so inserting near the end brings it back soon
    # without asking it immediately on the next turn when other cards remain.
    window = min(10, len(deck))
    offset = random.randint(1, window)
    insert_pos = max(0, len(deck) - offset)
    deck.insert(insert_pos, question)


def conjugation_game():
    score = 0
    errors = 0
    questions = 0
    deck = generate_question_deck()

    print("\nLittle French Verb Conjugation Game! -- Type 'STOP' to return to the menu.")
    while True:
        if not deck:
            print(f"You completed the deck with a score of {score}. Congratulations!")
            print(f"You made {errors} errors out of {questions} questions.")
            deck = generate_question_deck()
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
        if guess == 'stop':
            print(f"You ended the game with a score of {score} ({errors} errors out of {questions} questions).")
            break

        questions += 1
        if guess == normalize_input(q['answer']):
            score += 1
            print(f"Correct answer! Score: {score}")
        else:
            score -= 1
            errors += 1
            print(f"Wrong! The correct answer is: {q['answer']}. Score: {score}")
            reinsert_question(deck, q)


def print_header(title):
    line = "=" * 72
    print(f"\n{line}")
    print(f"  {title}")
    print(line)


def print_tense_rule(tense):
    rule = TENSE_RULES[tense]
    print_header(rule["title"])
    print(f"When to use: {rule['usage']}\n")
    print("How to form it:")
    for line in rule["formation"]:
        print(f"  {line}")
    print("\nKey tips & exceptions:")
    for tip in rule["tips"]:
        print(f"  - {tip}")


def get_verb_tag(verb):
    for category, verb_list in VERB_CATEGORIES.items():
        if verb in verb_list:
            return category
    return "Other"


def print_verb_table(verb):
    data = verbs[verb]
    tag = get_verb_tag(verb)
    print_header(f"VERB: {verb.upper()}  [{tag}]")

    # Two compact tables so output fits comfortably in an 80-column terminal.
    groups = [
        ("present", "imparfait", "passe compose"),
        ("futur simple", "conditionnel"),
    ]
    for group in groups:
        header = f"{'person':<8}" + "".join(f"{t:<22}" for t in group)
        print(header)
        print("-" * len(header))
        for idx, person in enumerate(persons):
            row = f"{person:<8}" + "".join(f"{data[t][idx]:<22}" for t in group)
            print(row)
        print()


def print_irregular_summary():
    print_header("QUICK REFERENCE: ALL VERBS (AUXILIARY, PAST PART., FUTUR STEM)")
    header = f"{'Verb':<13}{'Aux':<7}{'Past Part.':<12}{'Futur/Cond':<14}{'Present (je / nous / ils)'}"
    print(header)
    print("-" * 78)
    for verb, data in verbs.items():
        pc_je = data["passe compose"][0]
        aux = "etre" if pc_je.startswith("je suis ") else "avoir"
        past_part = pc_je.split()[-1]
        fut_je = data["futur simple"][0]
        fut_word = fut_je.split()[-1] if " " in fut_je else fut_je[2:]
        fut_stem = fut_word[:-2] + "-"
        pres_sample = f"{data['present'][0]} / {data['present'][3]} / {data['present'][5]}"
        print(f"{verb:<13}{aux:<7}{past_part:<12}{fut_stem:<14}{pres_sample}")
    print()


def pause_or_quit(prompt="Press Enter to continue (or type 'q' to go back): "):
    try:
        ans = input(prompt).strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    return ans != 'q'


def ripassone_rules_menu():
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

        if choice == '0' or choice.lower() == 'q':
            return
        elif choice == str(len(tenses) + 1):
            for idx, tense in enumerate(tenses):
                print_tense_rule(tense)
                if idx < len(tenses) - 1:
                    if not pause_or_quit("\nPress Enter for next tense (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("\nEnd of tense rules. Press Enter to return: ")
        elif choice.isdigit() and 1 <= int(choice) <= len(tenses):
            print_tense_rule(tenses[int(choice) - 1])
            pause_or_quit("\nPress Enter to return: ")
        else:
            print("Invalid choice. Please enter a number from the menu.")


def ripassone_verbs_menu():
    verb_list = list(verbs.keys())
    while True:
        print_header("RIPASSONE - VERB TABLES")
        for idx, (category, cat_verbs) in enumerate(VERB_CATEGORIES.items(), start=1):
            print(f"  {idx}. Browse category: {category} ({', '.join(cat_verbs)})")
        print(f"  {len(VERB_CATEGORIES) + 1}. Look up a specific verb by name")
        print(f"  {len(VERB_CATEGORIES) + 2}. Browse all {len(verb_list)} verbs one by one")
        print("  0. Back")

        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        categories = list(VERB_CATEGORIES.items())
        if choice == '0' or choice.lower() == 'q':
            return
        elif choice.isdigit() and 1 <= int(choice) <= len(categories):
            _, cat_verbs = categories[int(choice) - 1]
            for idx, verb in enumerate(cat_verbs):
                print_verb_table(verb)
                if idx < len(cat_verbs) - 1:
                    if not pause_or_quit("Press Enter for next verb (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("End of category. Press Enter to return: ")
        elif choice == str(len(categories) + 1):
            print("\nAvailable verbs:", ", ".join(verb_list))
            try:
                query = normalize_input(input("Enter verb name (or 'q' to cancel): "))
            except (EOFError, KeyboardInterrupt):
                print()
                return
            if query == 'q':
                continue
            if query in verbs:
                print_verb_table(query)
                pause_or_quit("Press Enter to return: ")
            else:
                print(f"Verb '{query}' not found in the list.")
        elif choice == str(len(categories) + 2):
            for idx, verb in enumerate(verb_list, start=1):
                print(f"\n[{idx}/{len(verb_list)}]")
                print_verb_table(verb)
                if idx < len(verb_list):
                    if not pause_or_quit("Press Enter for next verb (or 'q' to stop): "):
                        break
            else:
                pause_or_quit("End of verb list. Press Enter to return: ")
        else:
            print("Invalid choice. Please enter a number from the menu.")


def ripassone_guided():
    print_header("GUIDED RIPASSONE - FULL REFRESHER")
    print("Part 1: Tense rules (all 5 tenses)")
    print("Part 2: Quick reference table of all verbs")
    print("Part 3: Conjugation tables by verb group")
    if not pause_or_quit("\nPress Enter to start (or 'q' to cancel): "):
        return

    for tense in tenses:
        print_tense_rule(tense)
        if not pause_or_quit("\nPress Enter to continue (or 'q' to exit Ripassone): "):
            return

    print_irregular_summary()
    if not pause_or_quit("Press Enter to review verb tables by group (or 'q' to exit): "):
        return

    for category, cat_verbs in VERB_CATEGORIES.items():
        print_header(f"GROUP: {category}")
        print("Verbs in this group:", ", ".join(cat_verbs))
        if not pause_or_quit("\nPress Enter to see these verbs (or 'q' to exit): "):
            return
        for verb in cat_verbs:
            print_verb_table(verb)
            if not pause_or_quit("Press Enter for next verb (or 'q' to exit): "):
                return

    print("\nRipassone complete! You are ready for the Conjugation Game.")


def ripassone_mode():
    while True:
        print_header("RIPASSONE MODE (FRENCH VERBS REFRESHER)")
        print("  1. Guided Full Ripassone (rules -> summary table -> all verbs)")
        print("  2. Tense Rules & Endings Cheat Sheet")
        print(f"  3. Quick Reference Table (all {len(verbs)} verbs at a glance)")
        print("  4. Browse / Look Up Verb Conjugation Tables")
        print("  0. Back to Main Menu")

        try:
            choice = input("\nChoose an option: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        if choice == '1':
            ripassone_guided()
        elif choice == '2':
            ripassone_rules_menu()
        elif choice == '3':
            print_irregular_summary()
            pause_or_quit("Press Enter to return: ")
        elif choice == '4':
            ripassone_verbs_menu()
        elif choice == '0' or choice.lower() == 'q':
            return
        else:
            print("Invalid choice. Please enter 0-4.")


def main():
    while True:
        print_header("FRENCH VERBS TRAINER")
        print("  1. Conjugation Game (quiz)")
        print("  2. Ripassone (rules & verb tables refresher)")
        print("  0. Quit")

        try:
            choice = input("\nChoose a mode: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAu revoir!")
            break

        if choice == '1':
            conjugation_game()
        elif choice == '2':
            ripassone_mode()
        elif choice == '0' or choice.lower() in ('q', 'quit', 'stop'):
            print("Au revoir!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 0.")


if __name__ == "__main__":
    main()
