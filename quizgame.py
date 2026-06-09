score = 0

print("Welcome to the General Knowledge Quiz!")
print("Answer the 3 questions below.")
print("")

# Question 1
answer1 = input("What is the capital of France? ")
answer1 = answer1.strip().lower()
if answer1 == "paris":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The answer is Paris.")

# Question 2
answer2 = input("What is the largest planet in our solar system? ")
answer2 = answer2.strip().lower()
if answer2 == "jupiter":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The answer is Jupiter.")

# Question 3
answer3 = input("How many sides does a triangle have? ")
answer3 = answer3.strip().lower()
if answer3 == "3" or answer3 == "three":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! The answer is 3.")

print("")
print(f"Quiz over! Your final score is {score} out of 3.")