from collections import deque
import random

# ---------------------------
# 📚 БАЗА ПИТАНЬ
# ---------------------------
questions = [
    {"question": "I ___ never been to London", "answer": "have", "topic": "Present Perfect"},
    {"question": "She ___ yesterday", "answer": "went", "topic": "Past Simple"},
    {"question": "I ___ a book now", "answer": "am reading", "topic": "Present Continuous"},
    {"question": "He ___ already finished his homework", "answer": "has", "topic": "Present Perfect"},
    {"question": "They ___ to school every day", "answer": "go", "topic": "Present Simple"},
    {"question": "She ___ just arrived", "answer": "has", "topic": "Present Perfect"},
    {"question": "We ___ dinner when he came", "answer": "were having", "topic": "Past Continuous"},
    {"question": "I ___ this movie last week", "answer": "saw", "topic": "Past Simple"},
    {"question": "There ___ a cat on the table", "answer": "is", "topic": "Articles"},
    {"question": "She has ___ apple", "answer": "an", "topic": "Articles"}
]

# ---------------------------
# 🔗 ГРАФ ТЕМ
# ---------------------------
graph = {
    "Present Perfect": ["Past Simple", "Time expressions"],
    "Past Simple": ["Irregular verbs"],
    "Present Continuous": ["Present Simple"],
    "Articles": ["Countable nouns"],
    "Past Continuous": ["Past Simple"]
}

# ---------------------------
# 🔍 BFS - ПОШУК ПОВ’ЯЗАНИХ ТЕМ
# ---------------------------
def get_related_topics(graph, start_topics):
    visited = set()
    queue = deque(start_topics)

    result = set()

    while queue:
        topic = queue.popleft()
        if topic not in visited:
            visited.add(topic)
            result.add(topic)

            for neighbor in graph.get(topic, []):
                queue.append(neighbor)

    return result

# ---------------------------
# 🎯 ТЕСТУВАННЯ
# ---------------------------
def run_test(questions_list):
    wrong_topics = []
    correct_count = 0

    random.shuffle(questions_list)

    for q in questions_list:
        print("\n❓", q["question"])
        user_answer = input("Your answer: ").strip().lower()

        if user_answer == q["answer"]:
            print("✅ Correct")
            correct_count += 1
        else:
            print(f"❌ Wrong (correct: {q['answer']})")
            wrong_topics.append(q["topic"])

    print(f"\n📊 Result: {correct_count}/{len(questions_list)}")

    return wrong_topics

# ---------------------------
# 🔁 ГЕНЕРАЦІЯ НОВИХ ЗАВДАНЬ
# ---------------------------
def generate_practice(questions, topics):
    return [q for q in questions if q["topic"] in topics]

# ---------------------------
# 🧠 ОСНОВНА ЛОГІКА
# ---------------------------
def main():
    print("🎓 Welcome to Smart IELTS Trainer")

    # 1️⃣ Основний тест
    wrong_topics = run_test(questions)

    if not wrong_topics:
        print("\n🔥 Perfect! No mistakes!")
        return

    print("\n🧠 Your weak topics:", set(wrong_topics))

    # 2️⃣ Знаходимо пов’язані теми через граф
    related_topics = get_related_topics(graph, wrong_topics)

    print("🔗 Topics for improvement:", related_topics)

    # 3️⃣ Генеруємо нові завдання
    new_tasks = generate_practice(questions, related_topics)

    if not new_tasks:
        print("\n⚠️ No additional tasks found")
        return

    print("\n📘 Practice session based on your mistakes:")

    # 4️⃣ Друга спроба (практика)
    run_test(new_tasks)


# ---------------------------
# ▶️ ЗАПУСК
# ---------------------------
if __name__ == "__main__":
    main()