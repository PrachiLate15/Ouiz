def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C) Paris"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B) 4"
        },
        {
            "question": "What is the largest planet in our solar system?",
            "options": ["A) Earth", "B) Jupiter", "C) Saturn", "D) Mars"],
            "answer": "B) Jupiter"
        },
        {
            "question": "Who wrote 'Hamlet'?",
            "options": ["A) Charles Dickens", "B) Mark Twain", "C) William Shakespeare", "D) Jane Austen"],
            "answer": "C) William Shakespeare"
        }
    ]

    score = 0


    for index,q in enumerate(questions):
        print(f"Q{index + 1} : {q['question']}")
        for option in q['options']:
           print(option)

        answer = input("Select your answer A/B/C/D: ")
        if answer.strip().upper() == q['options'][0]:
               print("Correct!")
               score += 1
        else:
               print("Incorrect!")
    print(f"Your final score is: {score}/{len(questions)}")

run_quiz()