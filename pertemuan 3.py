questions = [
    "nilai a",
    "nilai b",
    "nilai c",
    "nilai d",
    "nilai e"
]

answers = [
    50,
    60,
    70,
    80,
    90
]
score = 0
index = 0

while index < len(questions):
    print()
    print("Question", index + 1)
    print(questions[index])

    answer = input("Your answer:")

    if answer == str(answers[index]):
        print("correct!")
        score = score + 1
    else:
        print("Incorrect!")
        print("Correct answer:", answers[index])

    print("Score:", score, "/", index + 1)
    index = index + 1
    
print()
print("QUIZ COMPLETE")
print("final score:",  score, "/", len(questions))
