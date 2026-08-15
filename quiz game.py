print("     QUIZ GAME")
print("Let's test your knowledge")
print()

choice = ""

# Combined score
total_score = 0
total_questions = 0

while True:

    # Main menu
    if choice not in ["1", "2", "3"]:

        print("1. Play Quiz")
        print("2. Create Your Own Quiz")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        # Keep asking until valid choice
        while choice not in ["1", "2", "3"]:
            print("Please enter only 1, 2 or 3.")
            choice = input("Enter your choice (1/2/3): ").strip()

    # Original Quiz Questions
    original_questions = [
        {
            "question": "What is the capital of India?",
            "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
            "answer": "B"
        },
        {
            "question": "Which language are we using?",
            "options": ["A. Java", "B. C++", "C. Python", "D. HTML"],
            "answer": "C"
        },
        {
            "question": "How many days are there in a week?",
            "options": ["A. 5", "B. 6", "C. 7", "D. 8"],
            "answer": "C"
        },
        {
            "question": "Which one is a programming language?",
            "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
            "answer": "A"
        },
        {
            "question": "What does CPU stand for?",
            "options": [
                "A. Central Process Unit",
                "B. Central Processing Unit",
                "C. Computer Personal Unit",
                "D. Control Processing Unit"
            ],
            "answer": "B"
        }
    ]

    # Play Original Quiz
    if choice == "1":
        questions = original_questions

    # Create Your Own Quiz
    elif choice == "2":

        questions = []

        number_of_questions = int(
            input("How many questions do you want to create? ")
        )

        for i in range(number_of_questions):

            print("\nEnter Question", i + 1)

            question_text = input("Enter your question: ")

            option_a = input("Enter option A: ")
            option_b = input("Enter option B: ")
            option_c = input("Enter option C: ")
            option_d = input("Enter option D: ")

            correct_answer = input(
                "Enter correct answer (A/B/C/D): "
            ).upper()

            while correct_answer not in ["A", "B", "C", "D"]:

                print("Please enter only A, B, C or D.")

                correct_answer = input(
                    "Enter correct answer (A/B/C/D): "
                ).upper()

            questions.append({
                "question": question_text,
                "options": [
                    "A. " + option_a,
                    "B. " + option_b,
                    "C. " + option_c,
                    "D. " + option_d
                ],
                "answer": correct_answer
            })

    # Exit
    elif choice == "3":

        print("Thank you for playing")
        break

    # Start Quiz
    score = 0

    for number, question in enumerate(questions, start=1):

        print(f"\nQuestion {number}: {question['question']}")

        for option in question["options"]:
            print(option)

        answer = input(
            "Enter your answer (A/B/C/D): "
        ).upper()

        while answer not in ["A", "B", "C", "D"]:

            print("Please enter only A, B, C or D.")

            answer = input(
                "Enter your answer (A/B/C/D): "
            ).upper()

        if answer == question["answer"]:

            print("Correct")
            score += 1

        else:

            print("Wrong")

            correct_answer = question["answer"]

            for option in question["options"]:

                if option.startswith(correct_answer):

                    print("Correct answer:", option)

    # Add this quiz's score to total score
    total_score += score
    total_questions += len(questions)

    # Final Result
    print("\nQuiz Finished")
    print("This Quiz Score:", score, "/", len(questions))
    print("Total Score:", total_score, "/", total_questions)

    percentage = (total_score / total_questions) * 100

    print("Percentage:", round(percentage, 2), "%")

    if percentage >= 80:
        print("Excellent")

    elif percentage >= 60:
        print("Good job")

    elif percentage >= 40:
        print("Keep practicing")

    else:
        print("Don't give up! Keep learning")

    # What to do next
    print("\nWhat would you like to do?")
    print("1. Play Quiz Again")
    print("2. Create Your Own Quiz")
    print("3. Exit")

    next_choice = input(
        "Enter your choice (1/2/3): "
    ).strip()

    # Keep asking until valid choice
    while next_choice not in ["1", "2", "3"]:

        print("Please enter only 1, 2 or 3.")

        next_choice = input(
            "Enter your choice (1/2/3): "
        ).strip()

    if next_choice == "1":

        choice = "1"
        continue

    elif next_choice == "2":

        choice = "2"
        continue

    elif next_choice == "3":

        print("Thank you for playing")
        break