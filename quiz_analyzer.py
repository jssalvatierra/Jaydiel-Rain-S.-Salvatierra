#JAYDIEL RAIN S. SALVATIERRA
quiz = []

for i in range(5):
    quizzes = int(input(f"Enter quiz {i+1} score: "))
    quiz.append(quizzes)

total = sum(quiz)
average = sum(quiz)/len(quiz)
minimum = min(quiz)
maximum = max(quiz)
ascending = sorted(quiz)
descending = sorted(quiz, reverse=True)

print("=====QUIZ SCORE REPORT=====")
print(f"quiz{quiz}")
print(f"number of quizzes: {len(quiz)}")
print(f"total score{total}")
print(f"average score{average}")
print(f"highest score{maximum}")
print(f"lowest score{minimum}")
print(f"ascending score{ascending}")
print(f"descending score{descending}")
print(f"original scores{quiz}")