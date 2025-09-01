import requests
import html
import random

def choose_difficulty():
    print("📊 Choose difficulty level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    choice = input("Enter 1, 2, or 3: ")
    if choice == "1":
        return "easy"
    elif choice == "2":
        return "medium"
    elif choice == "3":
        return "hard"
    else:
        print("⚠️ Invalid choice. Please enter 1, 2, or 3.\n")
        return choose_difficulty()

def get_questions(n=5, category=None, difficulty=None):
    url = f"https://opentdb.com/api.php?amount={n}"
    if category:
        url += f"&category={category}"
    if difficulty:
        url += f"&difficulty={difficulty}"
    url += "&type=multiple"

    response = requests.get(url)
    data = response.json()

    questions = []
    for item in data["results"]:
        question = html.unescape(item["question"])
        options = item["incorrect_answers"] + [item["correct_answer"]]
        options = [html.unescape(opt) for opt in options]
        random.shuffle(options)
        answer = options.index(html.unescape(item["correct_answer"]))
        questions.append({
            "question": question,
            "options": options,
            "answer": answer
        })
    return questions

def start_quiz(quiz):
    score = 0
    for i, q in enumerate(quiz):
        print(f"\nQuestion {i+1}: {q['question']}")
        for idx, opt in enumerate(q['options']):
            print(f"{idx + 1}. {opt}")

        while True:
            try:
                user_input = int(input("Choose the number of your answer: ")) - 1
                if 0 <= user_input < len(q['options']):
                    if user_input == q['answer']:
                        print("✅ Correct!")
                        score += 1
                    else:
                        print(f"❌ Wrong! The correct answer was: {q['options'][q['answer']]}")
                    break
                else:
                    print(f"⚠️ Please enter a number between 1 and {len(q['options'])}.")
            except ValueError:
                print("⚠️ Invalid input. Please enter a number.")
    print(f"\n🎉 You scored {score} out of {len(quiz)} points.")

if __name__ == "__main__":
    print("Welcome to the Quiz Generator! 🎉\n")
    difficulty = choose_difficulty()
    quiz = get_questions(n=5, difficulty=difficulty)
    start_quiz(quiz)
    print("\nThank you for playing! Goodbye! 👋")
