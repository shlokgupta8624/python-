import random

def random_question():
    questions = {
        1: "What is Python?",
        2: "What is a function?",
        3: "What is a variable?",
        4: "What is a loop?",
        5: "What is a list?",
        6: "What is a tuple?"
    }

    answers = {
        1: "python is a programming language",
        2: "a function is a block of code that performs a specific task",
        3: "a variable is a container used to store a value",
        4: "a loop is used to repeat a task multiple times",
        5: "a list is a collection that stores multiple values",
        6: "a tuple is like a list but it cannot be changed"
    }

    key = random.choice(list(questions.keys()))
    return key, questions[key], answers[key]


key, question, correct_ans = random_question()
print(question)

user_ans = input("Give me answer: ").lower()

if user_ans == correct_ans:
    print("Correct ✅")
else:
    print("Wrong ❌")
    print("Correct answer is:", correct_ans)
