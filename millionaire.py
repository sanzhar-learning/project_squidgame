print("Welcome to 'Who Wants to Be a Millionaire'!")
print("Answer each question by typing A, B, C, or D. Good luck!\n")

score = 0

# Question 1
print("1) What is the capital of France?")
print("A) Madrid")
print("B) Berlin")
print("C) Paris")
print("D) Rome")
answer = input("Your answer: ").strip().upper()
if answer == "C":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was C) Paris.\n")

# Question 2
print("2) Which planet is known as the Red Planet?")
print("A) Venus")
print("B) Mars")
print("C) Jupiter")
print("D) Saturn")
answer = input("Your answer: ").strip().upper()
if answer == "B":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was B) Mars.\n")

# Question 3
print("3) What is 7 * 8?")
print("A) 54")
print("B) 56")
print("C) 58")
print("D) 64")
answer = input("Your answer: ").strip().upper()
if answer == "B":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was B) 56.\n")

# Question 4
print("4) Which element has the chemical symbol 'O'?")
print("A) Gold")
print("B) Oxygen")
print("C) Silver")
print("D) Osmium")
answer = input("Your answer: ").strip().upper()
if answer == "B":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was B) Oxygen.\n")

# Question 5
print("5) Who wrote 'Romeo and Juliet'?")
print("A) Charles Dickens")
print("B) William Shakespeare")
print("C) Mark Twain")
print("D) Jane Austen")
answer = input("Your answer: ").strip().upper()
if answer == "B":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was B) William Shakespeare.\n")

# Question 6
print("6) Which ocean is the largest?")
print("A) Atlantic")
print("B) Indian")
print("C) Arctic")
print("D) Pacific")
answer = input("Your answer: ").strip().upper()
if answer == "D":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was D) Pacific.\n")

# Question 7
print("7) What is the square root of 81?")
print("A) 7")
print("B) 8")
print("C) 9")
print("D) 10")
answer = input("Your answer: ").strip().upper()
if answer == "C":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was C) 9.\n")

# Question 8
print("8) Which language is primarily spoken in Brazil?")
print("A) Spanish")
print("B) Portuguese")
print("C) French")
print("D) English")
answer = input("Your answer: ").strip().upper()
if answer == "B":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was B) Portuguese.\n")

# Question 9
print("9) In computing, what does 'CPU' stand for?")
print("A) Central Processing Unit")
print("B) Computer Personal Unit")
print("C) Central Program Unit")
print("D) Control Processing Unit")
answer = input("Your answer: ").strip().upper()
if answer == "A":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was A) Central Processing Unit.\n")

# Question 10
print("10) What color do you get by mixing red and white?")
print("A) Pink")
print("B) Purple")
print("C) Orange")
print("D) Brown")
answer = input("Your answer: ").strip().upper()
if answer == "A":
    print("Correct!\n")
    score = score + 1
else:
    print("Wrong. The correct answer was A) Pink.\n")

print("Quiz finished!")
print("Your final score is: " + str(score) + " out of 10")

if score == 10:
    print("You are a future millionaire!")
elif score >= 7:
    print("Great job — you're getting close!")
elif score >= 4:
    print("Not bad — keep practicing!")
else:
    print("Better luck next time — study and try again!")
