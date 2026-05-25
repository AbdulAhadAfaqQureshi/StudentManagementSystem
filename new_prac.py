# print("Welcome\n")
# ask_Qs = input("Wanna Play a Game? (yes/no) ").lower()
# if ask_Qs != "yes":
#     print("Good Bye")
#     quit()
#
# print("\nLet's go!! ")
# score = 0
#
# q1 = input("\nWhat does CPU stand for? ").lower()
# if q1 == "central processing unit":
#     print("Correct ✅")
#     score += 1
# else:
#     print("Incorrect incorrect ❌")
#
# q2 = input("What does GPU stand for? ").lower()
# if q2 == "graphical processing unit":
#     print("Correct ✅")
#     score +=1
# else:
#     print("Incorrect ❌")
#
# q3 = input("What does RAM stand for? ").lower()
# if q3 == "random access memory":
#     score +=1
#     print("Correct ✅")
# else:
#     print("Incorrect ❌")
#
# q4 = input("What does PSU stands for? ")
# if q4 == "power supply":
#     print("Correct ✅")
#     score+=1
# else:
#     print("Incorrect ❌")
#
# print(f"Your score:{score} ")
# print(f"Your score:{(score/4)*100}% ")

# ----------------------------------------------------------------------------------

# print("----------Welcome----------")
#
# cpu = "central processing unit"
# ram = "random access memory"
# psu = "power supply"
# gpu = "graphical user interface"
#
# while True:
#     ask_Qs = input("Wanna play? (yes/no) ").lower()
#     if ask_Qs == "no":
#         print("\nHave a Good Day!!😊")
#         quit()
#
#     print("\nLet play!!!")
#     score = 0
#
#     q1 = input("\nWhat CPU stand for? ").lower()
#     if q1 == cpu:
#         print("Correct ✅")
#         score +=1
#     else:
#         print("Incorrect ❌")
#
#     q2 = input("What RAM stand for? ").lower()
#     if q2 == ram:
#         print("Correct ✅")
#         score +=1
#     else:
#         print("Incorrect ❌")
#
#     q3 = input("What PSU stand for? ").lower()
#     if q3 == psu:
#         print("Correct ✅")
#         score +=1
#     else:
#         print("Incorrect ❌")
#
#     q4 = input("What GPU stand for? ").lower()
#     if q4 == gpu:
#         print("Correct ✅")
#         score+=1
#     else:
#         print("Incorrect ❌")
#
#     print(f"Your Total score: {score} ")
#     print(f"Your Total : {(score/4)*100}% ")
# --------------------------------------------------------------------

# import random
#
# ran_num = random.randint(1,100)
# attempt = 0
# while True:
#     guess = int(input("Enter your guess: "))
#     attempt +=1
#     if guess < ran_num:
#         print("Too low")
#     elif guess > ran_num:
#         print("Too high")
#     else:
#         print("Correct")
#         print(f"attempts: {attempt}")
#         break
# ---------------------------------------------
# import random
#
# print("Welcome Fake News Adda\n")
#
# subject = [
#     "Ansar is",
#     "Kashif is",
#     "Hasnain is",
#     "Hamza is",
# ]
#
# action = [
#     "Taking Charas",
#     "Taking Gutka",
#     "Taking Lolipop",
#     "Taking Ice",
# ]
#
# places = [
#     "in Own Plaza",
#     "near Anda More",
#     "near Nagan Chowrangi",
#     "near Saddar",
# ]
# while True:
#     sub = random.choice(subject)
#     act = random.choice(action)
#     place = random.choice(places)
#
#     print(f"Breaking News: {sub} {act} {place}?")
#
#     user_input = input("\nWant to get more news, then type (yes/no): ").lower()
#     if user_input == "no":
#         print("\nHave a Good Day.")
#         break


# 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111

# print("WELCOME TO AL-AHAD ATM")
#
# step_1 = input("Type (TAP) for further process: ").lower()
# if step_1 == "tap":
#     step_2 = input("Type your account type (Current/Saving/Default): ").lower()
#     if step_2 in ["current","default"]:
#         ask_amount = int(input("Enter amount: "))
#         if 500 <= ask_amount <= 25000 and ask_amount % 500 ==0:
#             print("Processing Successful, Thanks")
#         else:
#             print("Enter valid amount, must be in (500 - 25000)")
#     elif step_2 == "saving":
#         ask_q = input("Want a 'Profit' or 'Saving' amount? ").lower()
#         if ask_q in ["profit","saving"]:
#             ask_sav_amount = int(input("Enter amount: "))
#             if 500 <= ask_sav_amount <= 25000 and ask_sav_amount % 500 ==0:
#                 print("Processing Successful, Thanks")
#             else:
#                 print("Enter valid amount, must be in (500 - 25000)")


# 222222222222222222222222222222222222222222222222222222222222222222

# History_File = "history.txt"
# def show_history():
#     file = open(History_File, 'r')
#     lines = file.readlines()
#     if len(lines)==0:
#         print("No History Found!!")
#     else:
#         for line in reversed(lines):
#             print(line.strip())
#     file.close()
#
# def clear_history():
#     file = open(History_File, 'w')
#     file.close()
#     print("History Cleared.")
#
# def save_history(equation, result):
#     file = open(History_File, 'a')
#     file.write(f"{equation} = {result}\n")
#     file.close()
#
# def calculation(user_input):
#     parts = user_input.split()
#     if len(parts) != 3:
#         print("Format is not Valid.")
#         return
#
#     num1 = float(parts[0])
#     op = parts[1]
#     num2 = float(parts[2])
#
#     if op == "+":
#         result = num1 + num2
#     elif op == "-":
#         result = num1 - num2
#     elif op == "*":
#         result = num1 * num2
#     elif op == "/":
#         if num2 == 0:
#             print("Can't divide by zero")
#             return
#         result = num1/num2
#
#     else:
#         print("Invalid operator.")
#         return
#
#     if int(result) == result:
#         result = int(result)
#     print(f"Result {result}")
#     save_history(user_input,result)
#
# def main():
#     print("Simple calculator type (history, clear or exit)")
#     while True:
#         user_input = input("Enter calculation +,-,*,/ or history,clear,exit: ")
#         if user_input == "exit":
#             print("Good Bye")
#             break
#         elif user_input == "history":
#             show_history()
#         elif user_input == "clear":
#             clear_history()
#         else:
#             calculation(user_input)
#
# main()
#..............................................................................

# import random
#
# easy_level = ["hello","hi","what","if","sim","sun","moon"]
# medium_level = ["karachi","karimabad","steeltown","steelmills","jamprod","jimson","jacky"]
# hard_level = ["Samsung","Galaxy","Microphone","Teleport","Gamarays","Uvrays"]
#
# attempts = 0
#
# select_level = input("\nSelect your level,(easy, medium, hard): ").lower()
#
# if select_level == "easy":
#     computer_choice = random.choice(easy_level)
# elif select_level == "medium":
#     computer_choice = random.choice(medium_level)
# elif select_level == "hard":
#     computer_choice = random.choice(hard_level)
# else:
#     print("Invalid Choice 😐")
#     exit()
#
# print("\n---Guess the Secret Words---")
#
# while True:
#     guess = input("Type you Guess: ").lower()
#     attempts += 1
#
#     if guess == computer_choice:
#         print(f"Wow! you Guessed 🎉, your attempts {attempts} 🎉")
#         break
#
#     hint = ""
#
#     for i in range(len(computer_choice)):
#         if i < len(guess) and guess[i] == computer_choice[i]:
#              hint += guess[i]
#         else:
#             hint += "*"
#
#     print(f"Hint {hint}")
#
# print("Game Over, Thanks 😉")

# ;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;

# num = int(input("Enter number: "))
# i = 1
#
# while i<=10:
#     for i in range(1,11):
#         print(f"{num} x {i} = {num*i}")
#         i +=1

# ''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# username = input("Enter username: ")
#
# if len(username) > 12:
#     print("Username must not be more than 12 characters.")
#
# elif " " in username:
#     print("Username must not contain spaces.")
#
# elif any(char.isdigit() for char in username):
#     print("Username must not contain digits.")
#
# else:
#     print("Username is valid ✅")

# .........................................................................

# user_input = input("Enter your NIC or Card number: ")
# card_nums = user_input[-4:]
# print(f"xxxxx-xxxxx-{card_nums}")

# '''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# interst calculator

# principle = 0
# rate = 0
# time = 0
#
# while True:
#     print("\n===WELCOME===")
#     user_input = input("Want to know about interest? (yes/no)? ").lower()
#     if user_input == "no":
#         print("Have a good day")
#         break
#
#     elif user_input=="yes":
#         principle = float(input("Enter principle amount: "))
#         rate = float(input("Enter interest rate: "))
#         time = int(input("Enter time in year/s: "))
#
#         if principle<0 or rate<0 or time <0:
#             print("\ncan't less then zero.")
#
#         else:
#             total = principle*pow(1+rate/100,time)
#             print(f"\nBalance after {time}year/s {total:.2f}PKR")
#
#     else:
#         print("Type only (yes/no)")
#
# print("Bye 😊")


# -----------------------------------------------------------------------


# import time
# user_input = int(input("Enter time: "))
# for i in range(user_input,0,-1):
#     print(i)
#     time.sleep(3)
# print("Time Up!!😶")
# --------------------------------------------------------------

# dial = [(1,2,3),
#         (4,5,6),
#         ("*",0,"#")]
# for row in dial:
#     for j in row:
#         print(j,end=" ")
#     print()
# [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[

# questions = ("What is the longest river?",
#              "What is the real color of sun?",
#              "Pakistan national flower?",
#              "Pakistan first PM?")
#
# options = (("A.indus river","B.nile","C.atlanta"),
#            ("A.yellow","B.pink","C.white"),
#            ("A.jasmine","B.rose","C.sunflower"),
#            ("A.quiad-e-azam","B.allama iqbal","C.liaquat ali khan"))
#
# answers = ("B","C","A","C")
#
# question_num = 0
# guesses = []
# score = 0
# for question in questions:
#     print()
#     print(question)
#     for option in options[question_num]:
#         print(option)
#
#     guess = input("Enter options (A,B,C,D): ").upper()
#     guesses.append(guess)
#
#
#     if guess == answers[question_num]:
#         score +=1
#         print("Correct✅")
#     else:
#         print("Incorrect")
#         print(f"{answers[question_num]} is the correct answer")
#     question_num += 1
#
# print(f"total score: {score}")
# '''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# questions = ("What is the longest river?",
#              "What is the real color of sun?",
#              "Pakistan national flower?",
#              "Pakistan first PM?")
#
# options = (("A.indus river","B.nile","C.atlanta"),
#            ("A.yellow","B.pink","C.white"),
#            ("A.jasmine","B.rose","C.sunflower"),
#            ("A.quiad-e-azam","B.allama iqbal","C.liaquat ali khan"))
#
# answers = ("B","C","A","C")
#
# # question_num = 0
# guesses = []
# score = 0
# for index,question in enumerate(questions):
#     print()
#     print(question)
#     for option in options[index]:
#         print(option)
#
#     guess = input("Enter options (A,B,C): ").upper()
#     guesses.append(guess)
#
#
#     if guess == answers[index]:
#         score +=1
#         print("Correct✅")
#     else:
#         print("Incorrect")
#         print(f"{answers[index]} is the correct answer")
#     # question_num += 1
#
# print(f"total score: {score}")
# [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# menus = {"Pizza" : 20,
#          "Burger" : 50,
#          "Biryani" : 59,
#          "Tikka" : 88}
#
# consumer_bucket = []
# total = 0
#
# print("===Welcome===")
# for key,value in menus.items():
#     print(f"{key:10}: {value} PKR")
#
# while True:
#     user_choice = input("\nEnter your items or press 'q' to quit: ")
#     if user_choice == "q":
#         print("\nOrdering process stopped!!")
#         break
#     elif user_choice not in menus:
#         print("please select items form our menu only.")
#     else:
#         consumer_bucket.append(user_choice)
#         total += menus[user_choice]
#         print(f"{user_choice} added")
#
# print("\n===Your Order===")
# for item in consumer_bucket:
#     print(f"{item:10} : {menus[item]} PKR")
#
# print(f"\nTotal price: {total:2} Rs")

# ]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# menus = {"Pizza" : 20,
#          "Burger" : 50,
#          "Biryani" : 59,
#          "Tikka" : 88}
#
# consumer_bucket = []
# total = 0
#
# print("===Welcome===")
# for key,value in menus.items():
#     print(f"{key:10}: {value} PKR")
#
# while True:
#     user_choice = input("\nEnter your items, type 'remove' for remove any item or press 'q' to quit: ")
#
#     if user_choice == "q":
#         print("\nOrdering process stopped!!")
#         break
#
#     elif user_choice == "remove":
#         exclude_item = input("Enter item name, you want to remove: ")
#         if exclude_item in consumer_bucket:
#             consumer_bucket.remove(exclude_item)
#             total -= menus[exclude_item]
#             print(f"This items removed {exclude_item}")
#             print(f"\nTotal price: {total:2} Rs")
#
#     elif user_choice not in menus:
#         print("please select items form our menu only.")
#
#     else:
#         consumer_bucket.append(user_choice)
#         total += menus[user_choice]
#         print(f"{user_choice} added")
#         print(f"\nTotal price: {total:2} Rs")
#
# print("\n===Your Order===")
# for item in consumer_bucket:
#     print(f"{item:10} : {menus[item]} PKR")
#
# print(f"\nTotal price: {total:2} Rs")
# -----------------------------------------------------------------------------------

# /////////////////////////////////////////////////////////////\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

# balance = 0
#
# def show_bal():
#     print(f"\nYour balance is {balance}")
#
# def deposit_bal():
#     global balance
#     amount = int(input("Enter amount: "))
#     if amount<0:
#         print("Invalid amount")
#     else:
#         balance += amount
#         print(f"{amount} deposited")
#
#
# def withdrawl():
#     global balance
#     amount = int(input("Enter amount: "))
#     if amount>balance:
#         print("Insufficiant Balance")
#     elif amount<0:
#         print("Amount must be grater than zero.")
#     else:
#         balance -= amount
#         print(f"{amount} withdrawl")
#
#
# def banking_system():
#     while True:
#         print("\n===Welcome AD System===")
#         print("1. Show balance")
#         print("2. Deposit amount")
#         print("3. Withdrawl amount")
#         print("4. Exit")
#
#         user_input = input("Enter you choice (1 to 4): ")
#         if user_input == "1":
#             show_bal()
#         elif user_input == "2":
#             deposit_bal()
#         elif user_input == "3":
#             withdrawl()
#         elif user_input == "4":
#             print("Thanks for using AD Bank")
#             exit()
#
# banking_system()


# agiannnnnnnnnnnnnnnnnnnnn


# def show_bal(balance):
#     print(f"Your Balance {balance}")
#
#
# def deposit_bal(balance,amount):
#     if amount < 0:
#         print("Invalid amount")
#     else:
#         balance += amount
#         print(f"{amount} Deposited")
#         print(f"your Balance {balance} Updated")
#     return balance
#
#
# def withdrawl(balance,amount):
#     if amount > balance:
#         print("Insufficient balance")
#     elif amount < 0:
#         print("Must be grater than zero")
#     else:
#         balance -= amount
#         print(f"Your withdrawl amount {amount}")
#         print(f"Your balance now {balance}")
#     return balance
#
#
#
# def bank_system():
#     balance = 0
#     while True:
#         print("\n+++Welcome+++")
#         print("1. Show Balance")
#         print("2. Deposit amount")
#         print("3. Withdrawl amount")
#         print("4. Exit")
#
#         user_choice = input("Choose options from (1 to 4): ")
#
#         if user_choice == "1":
#             show_bal(balance)
#         elif user_choice == "2":
#             amount = int(input("Enter amount: "))
#             balance = deposit_bal(balance,amount)
#         elif user_choice == "3":
#             amount = int(input("Enter amount: "))
#             balance =withdrawl(balance,amount)
#         elif user_choice == "4":
#             print("Thanks for using AD service")
#             exit()
#
# bank_system()





# users_bal = {"ali":500,
#          "hamza":850,
#          "sameer": 150,
#          "huda": 250}
#
# def show_bals(balance):
#     print(f"Your balance is {balance}")
#
# def deposit_bal(balance,amount):
#     if amount<0:
#         print(f"amount must be grater than zero")
#     else:
#         balance+=amount
#         print(f"your amount {users_bal[amount]} updated ")
#         print(f"your amount {users_bal[balance]}")
#         return balance
#
# def withdral(balance, amount):
#     if amount<balance:
#         print("Invalid")
#     elif amount>balance:
#         print("Insufficiant balance")
#     else:
#         balance -= amount
#         print(f"Your amount {users_bal[amount]} drawl")
#         print(f"Your amount {users_bal[balance]} now")
#         return balance
#
#
# def main_bank_system():
#     while True:
#         print("---WelCome---")
#         print("1. Show Balance")
#         print("2. Deposit amount")
#         print("3. Withdrawl amount")
#         print("4. Exit")
#
#         ask1_user = input("chose option (1 to 4): ")
#         if ask1_user == "4":
#             print("Thanks for using AD service")
#             exit()
#         elif ask1_user == input("Enter your name: "):
#             if ask1_user == users_bal[ask1_user]:
#                 ask3 = input("What would you like: ")
#
#                 if ask3 == ask1_user:
#                      show_bals(users_bal[ask1_user])
#                 elif ask3 == ask1_user:
#                     amount = int(input('Enter amount: '))
#                     deposit_bal(users_bal[ask1_user],amount)
#                 elif ask3 == ask1_user:
#                     amount = int(input("Enter amount: "))
#                     withdral(users_bal[ask1_user],amount)
#                 else:
#                     print("Wrong information")
#
# main_bank_system()

# |||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||\\

# users_bal = {"ali":500,
#          "hamza":850,
#          "sameer": 150,
#          "huda": 250}
#
# def show_bals(bsdk):
#     print(f"Your balance is {bsdk}")
#
# def deposit_bal(balance,amount):
#     if amount<0:
#         print(f"amount must be grater than zero")
#     else:
#         balance+=amount
#         print(f"your amount {amount} updated ")
#         print(f"your balance {balance}")
#         return balance
#
# def withdral(balance, amount):
#     if amount>balance:
#         print("Insufficiant balance")
#         return
#     else:
#         balance -= amount
#         print(f"Your amount {amount} drawl")
#         print(f"Your balance {balance} now")
#         return balance
#
#
# def main_bank_system():
#
#     print("Welcome to AD ATM\n")
#     name = input("Enter your name: ")
#     if name not in users_bal:
#         print("Name not found")
#         return
#
#     while True:
#         print("---WelCome---")
#         print("1. Show Balance")
#         print("2. Deposit amount")
#         print("3. Withdrawl amount")
#         print("4. Exit")
#
#         ask1_user = input("chose option (1 to 4): ")
#         if ask1_user == "1":
#             show_bals(users_bal[name])
#         elif ask1_user == "2":
#             amount = int(input("Enter amount: "))
#             users_bal[name] = deposit_bal(users_bal[name],amount)
#         elif ask1_user == "3":
#             amount = int(input("Enter amount: "))
#             users_bal[name] = withdral(users_bal[name],amount)
#         elif ask1_user == "4":
#             print("Thanks for using AD System")
#             break
#         else:
#             print("Invalid Choice")
#
# main_bank_system()

#ooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooo

# a = 3.14 * radius**2
# c = 2 * 3.14 * radius
# radius will be given

# def circle_info(r):
#     area = 3.14 * r ** 2
#     circum = 2 * 3.14 * r
#     return area,circum
#
# radiuss = int(input("Enter the radius: "))
# circle = circle_info(radiuss)
# print(circle)

# def greet(name='there'):
#     return f"Hello {name}"
#
# actual_name = input("Enter your name: ")
# print(greet(actual_name))

#lllllllllllllllllllllllllllllllllllllllllllllllllllllllllllll
# sq = int(input('Enter num: '))
# cube = lambda x:sq**3
# print(cube(sq))

# ........................................

# def eve_generator(limit):
#     for i in range(2,limit+1,2):
#         yield i
#
# for n in eve_generator(10):
#     print(n)

# 1111111111111111111111111111111111111111111111111111111111111

# List Comprehension

# nums= [-2,5,-1,7]
#
# replace_with_0 = [i if i>0 else 0 for i in nums ]
# print(replace_with_0)

# nums= [1,2,2,3,1]
#
#
# num_with_pair = [i for i in nums if i==set(i) ]
# print(num_with_pair)



# students  = {}
# while True:
#     print("===Student Manager System===")
#     print(" 1. Add student")
#     print(" 2. View student")
#     print(" 3. Check stu result")
#     print(" 4. Exit")
#
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         name = input("Enter student name: ").title()
#         roll_num = input("Assign Roll number: ")
#         try:
#             marks = int(input("Enter marks: "))
#             if marks > 100 or marks <0:
#                 print("Marks should be under 100")
#             else:
#                 # students[201] = {"name":kim, "marks":88}
#                 students[roll_num] = {"name": name, "marks": marks}
#                 print(f"{name} is added with roll number {roll_num}.")
#         except:
#             print("marks should be under 100")
#     elif choice == "2":
#         if not students:
#             print("No student found")
#         else:
#             print("\n Students")
#             for roll_num,info in students.items():
#                 print(f"{info['name']} Roll number {roll_num}")
#
#     elif choice == "3":
#         roll_num = input("Enter roll number: ")
#         print(f"Roll number {roll_num}")
#
#         if roll_num in students:
#             name = students[roll_num]['name']
#             marks = students[roll_num]['marks']
#             if marks < 40:
#                 print(f"{name} got {marks}")
#             else:
#                 print(f"{name} got {marks}")
#         else:
#             print("Student not found")
#
#     elif choice == "4":
#         print("Good Bye")
#         break
#
#     else:
#         print("Select Correct option from (1 to 4) only.")

# //////////////////////////////////////////////////////

# import random
# import string
#
# pas_dict = {}
#
# try:
#     with open("pas_dict.txt", "r") as file:
#         for line in file:
#             web,pasw = line.strip().split(":")
#             pas_dict[web] = pasw
#
# except:
#     pass
#
# def pasw_generator():
#     mixer = string.ascii_letters + string.digits + "/.,;['=-'"
#     merger = "".join(random.choice(mixer) for _ in range(8))
#     return merger
#
# while True:
#     print("---Password Manager---")
#     print("1. Save Password")
#     print("2. View Password")
#     print("3. Generate Password")
#     print("4. Exit")
#
#     choice = input("Enter choice: ")
#     if choice == "1":
#         website_name = input("Enter website name: ")
#         pasw = input("Enter password: ")
#         pas_dict[website_name] = pasw
#
#         with open("pas_dict.txt", "a") as file:
#             file.write(f"{website_name}:{pasw}\n")
#             print("Saved!!")
#
#     elif choice == "2":
#         if not pas_dict:
#             print("Not Found")
#         else:
#             for website_name,pasw in pas_dict.items():
#                 print(f"{website_name}:{pasw}")
#
#     elif choice == "3":
#         print(f"Generating Password... {pasw_generator()}")
#
#     elif choice == "4":
#         print("Good Bye")
#         break
#
#     else:
#         print("Invalid Choice!!")

# oooooooooooooooooooooooooooooooooooooooooooooooo

# def reverse_string(reversee):
#     return "".join(reversed(reversee))
#
# after_reverse = reverse_string("PAKISTAN")
# print(f"after reserve ---> {after_reverse}")


# com_vowels = "aeiou"
# def is_vowels(vols):
#     return  any( i in com_vowels for i in vols)
#
# vowels1 = is_vowels("lion")
# vowels2 = is_vowels("panda")
# vowels3 = is_vowels("monkey")
# vowels4 = is_vowels("zebra")
#
# print(vowels1)
# print(vowels2)
# print(vowels3)
# print(vowels4)


# com_vowels = "aeiou"
# def is_vowels(vols):
#     return  any( i in com_vowels for i in vols)
#
# user_input = input("Enter characters: ")
# result = is_vowels(user_input)
# print(result)

