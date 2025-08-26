print("Welcome to the Kaun Banega Crorepati (KBC) Quiz Game!\nLet's test your knowledge. \nYou have to answer 10 questions correctly to win the game.\nEach correct answer gives you 1000 points.\nGood luck!\n")
score = 0
counter = 0
questions = ["Q1:- What is the capital of France? \nOptions: a) Berlin b) Madrid c) Paris d) Rome",
            "Q2:- What is 2 + 2? \nOptions: a) 3 b) 4 c) 5 d) 6", 
            "Q3:- What is the largest planet in our solar system? \nOptions: a) Earth b) Jupiter c) Mars d) Saturn",
            "Q4:- What is the smallest prime number? \nOptions: a) 0 b) 1 c) 2 d) 3",
            "Q5:- What is the capital of India? \nOptions: a) Mumbai b) New Delhi c) Kolkata d) Chennai",
            "Q6:- Who wrote 'Geeta'? \nOptions: a) Vyasa b) Valmiki c) Tulsidas d) Kalidas",
            "Q7:- What is the boiling point of water? \nOptions: a) 90°C b) 100°C c) 110°C d) 120°C",
            "Q8:- Who painted the Mona Lisa? \nOptions: a) Vincent van Gogh b) Pablo Picasso c) Leonardo da Vinci d) Claude Monet",
            "Q9:- What is the chemical symbol for gold? \nOptions: a) Ag b) Au c) Gd d) Go",
            "Q10:- What is the largest mammal in the world? \nOptions:  a) Elephant b) Blue Whale c) Giraffe d) Great White Shark"]

answers = ['c', 'b', 'b', 'c', 'b', 'a', 'b', 'c', 'b', 'b']
# for i in range(len(questions)):
#     print(questions[i])
#     user_answer = input("Your answer (a/b/c/d): ").lower()
#     if user_answer == answers[i]:
#         score += 1
#         print("Correct!\n")
#     else:
#         print(f"Wrong! The correct answer was {answers[i]}.\n")

for i in range(len(questions)):
    print(questions[i])
    user_answer = input("Your answer (a/b/c/d): ").lower()
    if user_answer == answers[i]:
        score += 1000
        counter += 1
        print("Correct!\n")
    else:
        print(f"Wrong! The correct answer was {answers[i]}.\n")

if counter == 10:
    print("Congratulations! You've answered all questions correctly and won the game!")
    print(f"Your wining rewards is: {score}")
else:
    print(f"You answered {counter} questions correctly. Better luck next time!")
    print(f"Your wining rewards is: {score}")