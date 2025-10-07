import json
import os
import random
from datetime import date

FILE = "questions.json"
STATE_FILE = "last_question.json"


def load_questions():
    if not os.path.exists(FILE):
        print(" Nie znaleziono pliku questions.json – tworzę nowy...")
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
        return []
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                print(" Błąd formatu pliku questions.json")
                data = []
            return data
    except json.JSONDecodeError:
        print(" Błąd odczytu JSON – plik uszkodzony")
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False, indent=2)
        return []


def save_questions(questions):
    try:
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(questions, f, ensure_ascii=False, indent=2)
        print(" Zapisano dane do questions.json")
    except Exception as e:
        print(f"błąd przy zapisie pliku: {e}")


def load_state():
    """Wczytuje ostatnie wylosowane pytanie i datę."""
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"date": None, "question": None}


def save_state(state):
    """Zapisuje stan (data + ostatnie pytanie)."""
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def show_daily_question():
    """Pokazuje jedno pytanie dziennie."""
    questions = load_questions()
    if not questions:
        print("ak pytań w puli. Dodaj najpierw kilka pytań.")
        return
    today = str(date.today())
    state = load_state()

    if state["date"] == today and state["question"]:
        q = state["question"]
        print(f"\nPytanie dnia ({today}): {q['q']}")
        for i, c in enumerate(q["choices"], start=1):
            print(f"  {i}. {c}")
        answer = input("\nTwoja odpowiedź: ").strip()
        if answer.lower() == q["answer"].lower():
            print("dobrze!")
        else:
            print(f"Źle. Poprawna odpowiedź to: {q['answer']}")
        return

    q = random.choice(questions)
    state = {"date": today, "question": q}
    save_state(state)
    print(f"\n Nowe pytanie dnia ({today}): {q['q']}")
    for i, c in enumerate(q["choices"], start=1):
        print(f"  {i}. {c}")
    answer = input("\nTwoja odpowiedź: ").strip()
    if answer.lower() == q["answer"].lower():
        print("Dobrze!")
    else:
        print(f"Źle. Poprawna odpowiedź to: {q['answer']}")


def add_question():
    """Pozwala studentowi dodać nowe pytanie do puli."""
    q = input("Wpisz treść pytania: ").strip()
    choices = []
    while True:
        choice = input("Dodaj możliwą odpowiedź (lub zostaw puste, by zakończyć): ").strip()
        if not choice:
            break
        choices.append(choice)
    if not choices:
        print("Musisz dodać przynajmniej jedną odpowiedź.")
        return
    answer = input("Podaj poprawną odpowiedź (musi być jedną z opcji): ").strip()
    if answer not in choices:
        print("Poprawna odpowiedź musi być spośród podanych opcji.")
        return
    questions = load_questions()
    questions.append({"q": q, "choices": choices, "answer": answer})
    save_questions(questions)
    print("pytanie dodane do puli!")


def main():
    print("=== QUIZ DZIENNY STUDENTA ===")
    while True:
        print("\nMenu:")
        print("1. Pytanie dnia ")
        print("2. Dodaj pytanie")
        print("3. Wyjście ")
        choice = input("Wybierz opcję: ").strip()
        if choice == "1":
            show_daily_question()
        elif choice == "2":
            add_question()
        elif choice == "3":
            print("Do zobaczenia jutro 👋")
            break
        else:
            print("Niepoprawny wybór.")


if __name__ == "__main__":
    main()
