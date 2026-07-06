q = ['1. Which of these is known as the \"National Fruit of India\"?','2. How many players are there in a cricket team on the field?','3. Which planet is known as the Red Planet?','4. Which gas do plants absorb from the atmosphere during photosynthesis?','5. Which is the largest desert in the world?']
a1 = ["A. Apple","B. Mango","C. Banana","D. Orange"]
a2 = ["A. 9","B. 10","C. 11","D. 12"]
a3 = ["A. Venus","B. Mars","C. Jupiter","D. Saturn"]
a4 = ["A. Oxygen","B. Carbon Dioxide","C. Nitrogen","D. Hydrogen"]
a5 = ["A. Sahara Desert","B. Arabian Desert","C. Gobi Desert","D. Kalahari Desert"]
amt = [20000, 40000, 60000, 80000, 100000]

print(q[0])
for option in a1:
    print(option)
ans = input("Enter your Option: ")
if ans in ["B","b","mango","Mango"]:
    print("This is the correct answer!")
    print("You won Rs.",amt[0])
else:
    print("This is the wrong answer!")
    print("The correct answer is",a1[1])
    print("You won nothing!")
    print("Thank you for playing with us!")
    exit()

print(q[1])
for option in a2:
    print(option)
ans = input("Enter your Option: ")
if ans in ["c","C","11"]:
    print("This is the correct answer!")
    print("You won Rs.",amt[1])
else:
    print("This is the wrong answer!")
    print("The correct answer is",a2[2])
    print("You won totally Rs.",amt[0])
    print("Thank you for playing with us!")
    exit()

print(q[2])
for option in a3:
    print(option)
ans = input("Enter your Option: ")
if ans in ["b","B","Mars","mars"]:
    print("This is the correct answer!")
    print("You won Rs.",amt[2])
else:
    print("This is the wrong answer!")
    print("The correct answer is",a3[1])
    print("You won totally Rs.",amt[1])
    print("Thank you for playing with us!")
    exit()

print(q[3])
for option in a4:
    print(option)
ans = input("Enter your Option: ")
if ans in ["b","B","Carbon Dioxide","carbon dioxide"]:
    print("This is the correct answer!")
    print("You won Rs.",amt[3])
else:
    print("This is the wrong answer!")
    print("The correct answer is",a4[1])
    print("You won totally Rs.",amt[2])
    print("Thank you for playing with us!")
    exit()

print(q[4])
for option in a5:
    print(option)
ans = input("Enter your Option: ")
if ans in ["a","A","Sahara Desert","sahara desert"]:
    print("This is the correct answer!")
    print("You won Rs.",amt[4])
else:
    print("This is the wrong answer!")
    print("The correct answer is",a5[0])
    print("You won totally Rs.",amt[3])
    print("Thank you for playing with us!")
    exit()
# import sys

# q = [
#     'Which of these is known as the "National Fruit of India"?',
#     'How many players are there in a cricket team on the field?',
#     'Which planet is known as the Red Planet?',
#     'Which gas do plants absorb from the atmosphere during photosynthesis?',
#     'Which is the largest desert in the world?'
# ]

# a1 = ["A. Apple", "B. Mango", "C. Banana", "D. Orange"]
# a2 = ["A. 9", "B. 10", "C. 11", "D. 12"]
# a3 = ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"]
# a4 = ["A. Oxygen", "B. Carbon Dioxide", "C. Nitrogen", "D. Hydrogen"]
# a5 = ["A. Sahara Desert", "B. Arabian Desert", "C. Gobi Desert", "D. Kalahari Desert"]

# amt = [20000, 40000, 60000, 80000, 100000]


# def ask_question(question, options, correct_answers, correct_option, prize):
#     print(question)

#     for option in options:
#         print(option)

#     ans = input("Enter your Option: ")

#     if ans in correct_answers:
#         print("This is the correct answer!")
#         print("You won Rs.", prize)
#         print()
#     else:
#         print("This is the wrong answer!")
#         print("The correct answer is", correct_option)
#         print("You won nothing!")
#         print("Thank you for playing with us!")
#         sys.exit()


# ask_question(
#     q[0],
#     a1,
#     ["B", "b", "Mango", "mango"],
#     a1[1],
#     amt[0]
# )

# ask_question(
#     q[1],
#     a2,
#     ["C", "c", "11"],
#     a2[2],
#     amt[0] + amt[1]
# )

# ask_question(
#     q[2],
#     a3,
#     ["B", "b", "Mars", "mars"],
#     a3[1],
#     amt[0] + amt[1] + amt[2]
# )

# ask_question(
#     q[3],
#     a4,
#     ["B", "b", "Carbon Dioxide", "carbon dioxide"],
#     a4[1],
#     amt[0] + amt[1] + amt[2] + amt[3]
# )

# ask_question(
#     q[4],
#     a5,
#     ["A", "a", "Sahara Desert", "sahara desert"],
#     a5[0],
#     amt[0] + amt[1] + amt[2] + amt[3] + amt[4]
# )

# print("Congratulations!")
# print("You won Rs.", sum(amt))