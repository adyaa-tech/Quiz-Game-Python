import random
while True:
    print("\nChoose difficulty:")
    print("1.Easy (1-50):")
    print("2.Medium (1-100):")
    print("3.Hard (1-500):")
    difficulty = input("Enter your choice: ")
    if difficulty =="1":
        secret_number = random.randint(1,50)
    elif difficulty =="2":
        secret_number = random.randint(1,100)
    elif difficulty =="3":
        secret_number = random.randint(1,500)
    else:
        print("Invalid choice")
        continue
        
    attempts = 0
    while True:
        guess = int(input("Guess the number: "))
        if difficulty == "1" and (guess < 1 or guess > 50):
            print("Invalid guess! Please enter a number between 1 and 50.")
            continue
        elif difficulty == "2" and (guess < 1 or guess > 100):
            print("Invalid guess! Please enter a number between 1 and 100.")
            continue
        elif difficulty == "3" and (guess < 1 or guess > 500):
            print("Invalid guess! Please enter a number between 1 and 500.")
            continue
        attempts += 1
        if guess == secret_number:
            print("Correct! ")
            print("You guessed it in", attempts, "attempts!")
            break
        elif guess < secret_number:
            print("Too low! ")
        else:
            print("Too high! ")
    play_again = input("Play again? (yes/no): ")
    while play_again.lower() not in ["yes", "no"]:
        print("Please enter only yes or no")
        play_again = input("Play again? (yes/no): ")
    if play_again.lower() == "no":
        print("Thank you for playing")
        break




