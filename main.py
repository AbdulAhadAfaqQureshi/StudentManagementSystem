# x=2
# y=10
# print(x*y)
# print(x+y)
# print(x-y)
# print(x/y)
# print(x%y)
# print((x+2)*(x-6))
# from os.path import split

# first="Hello"
# sec="World"
# sum=first+" "+sec
# print(sum)

# text="python"
# print(len(text))

# word="python"
# print(word[0])
# print(word[-1])

# text="kesehobhai"
# print(text[0:5])
# print(text[5])
# print(text[5:])

# text= "hello world"
# print(text.upper())
# print(text.lower())
# print(text.title())

# text="python is fun"
# print("python" in text)
# print("java" in text)

# text="hello, python!"
# print(text.startswith("hello"))
# print(text.endswith("!"))

# sen="python is fun"
# word=sen.split()
# print(word)

# sen="i love java"
# print(sen.replace("java", "python"))

# a = 2
# b = 5
# sum = a + b
# print(sum)

# name = input("name: ")
# age = int(input("age: "))
# price = float(input("price: "))
#
# print("My name is", name, "and I am", age,"years old.")

# light = input("The light color is : ")
#
# if(light == "red"):
#     print("stop")
# elif(light == "green"):
#     print("start the engine")
# elif(light == "yellow"):
#      print("go ahead")
# else:
#      print("error")

# A = int(input("A : "))  # Fixed closing parenthesis
# G = input("M or F: ")
#
# if (A == 1 or A == 2) and G == "M":  # Fixed comparison
#     print("fee is 100")
# elif (A == 3 or A == 4) or G == "F":  # Fixed logic
#     print("fee is 200")
# elif A == 5 and G == "M":  # Fixed comparison
#     print("fee is 300")

# one = int(input("Enter the number one:"))
# two= int(input("Enter the number two:"))
# print("The sum is:", one + two)

# side = float(input("Enter the number one:"))
# print("area is:", side **2)

# a = float(input("Enter the number one:"))
# b = float(input("Enter the number one:"))
# print("avg:", (a+b)/2)

# a = int(input("Enter the number:"))
# b = int(input("Enter the number:"))
#
# print(a>=b)

# name = input("Enter the first name:")
# print(len(name))

# str = "Hello $ how are you $ how many $ is here $"
# print(str.count("$"))

# nums = int(input("Enter the number: "))
# if(nums % 2 == 0):
#     print("even")
# else:
#     print("odd")

# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# c = int(input("Enter the third number: "))
#
# if(a>=b and a>=c):
#     print("this is high no.", a)
# elif(b>=c):
#     print("this is high no.", b)
# else:
#     print("this is high no.", c)

# x = int(input("Enter the first number: "))
#
# if( x % 7 == 0):
#     print("Yes it's a multiple")
# else:
#     print("It's not a multiple")

# movies = []

# mov1 = input("enter 1 movie:")
# mov2 = input("enter 2 movie:")
# mov3 = input("enter 3 movie:")
#
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)

# grades = ("A", "B","C","A","F","A","A")
# print(grades.count("A"))

# grades = ["A", "B","D","C","A","F","A","A"]
# grades.sort()
# print(grades)
#
# grades = ["A", "B","D","C","A","F","A","A"]
# print(grades.sort())

# dict = {
#
#     "cat" : "a small animal",
#     "table" : ["wood", "furniture"]
# }
# print(dict)

# set = {
#     "python", "java", "java", "js", "js", "python","c++", "c","c++"
# }
# print(len(set))
# print(set)

# marks = {}
# x = int(input("Enter the Physics:"))
# marks.update({"Physics" : x})
#
# x = int(input("Enter the Math:"))
# marks.update({"Math" : x})
#
# x = int(input("Enter the Comp:"))
# marks.update({"Comp" : x})
#
# print(marks)

# values = {
#     ("float", 9.0),
#     ("int" , 9)
# }
# print(values)

          # Loops
# i = 1
# while i<=10:
#     print("Abdul Ahad")
#     i += 1
#     print(i)

# i = 1
# while i<=100:
#     print(i)
#     i += 1

# z = 100
# while z>=1:
#     print(z)
#     z-=1

# n = int(input("Enter the number:"))
# i = 1
# while i<=10:
#     print(n*i)
#     i += 1


# num = [2,4,6,8,10,12]
# z = 0
# while z < len(num):
#     print(num[z])
#     z += 1

# i = 1
# while i <= 10:
#     if(i == 3):
#         i += 1
#         continue
#     print(i)
#     i += 1

# Foods = ("Biryani", "Beef Burger", "Pulao")
# for items in Foods:
#     print(items)

# str = "apnacollege"
# for char in str:
#     if(char == "o"):
#         print("o is found")
#         break
#     print(char)
# else:
#         print("End")

# list = [1, 4, 9, 16, 25, 36, 49, 64, 81,100]
# for item in list:
#     print(item)

# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81,100,49]
# x = 49
# i = 0
# for el in nums:
#     if(el == x):
#         print("found at", i)
#     i += 1

# for i in range(100,0, -1):
#     print(i)

# n = int(input("Enter number: "))
# for i in range(1,11):
#     print(n*i)

# n = 5
# sum = 0
# for i in range(1, n+1):
#     sum += i
#     print(sum)

# n = 5
# sum = 0
# i = 1
# while i <= n:
#     sum += i
#     i += 1
#     print(sum)

# n = 7
# fact = 1
# i = 1
# while i <= n:
#     fact *= i
#     i += 1
# print("The Factorial is", fact)

# def sums(a,b):
#     add = a + b
#     print(add)
#     return add
#
# sums(5,6)
# sums(7,9)
# sums(2,3)

# def cals(a,b,c):
#     sum = a+b+c
#     avg = sum/3
#     print(avg)
#     return avg
#
# cals(4,5,8)

# cities = ["Karachi", "Lahore", "Multan", "Sialkot"]
# heros = ["Spider", "Super","Iron"]
#
# def names(list):
#     print(len(list))
#
# names(cities)
# names(heros)

# def cals(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#     print(fact)
# cals(4)

# def converter(usd_value):
#     pkr = usd_value * 300
#     print(usd_value, "USD=", pkr, "PKR")
#
# converter(5)

# num = int(input("Enter number: "))
#
# def odd_even(n):
#     if (n % 2 == 0):
#         return "Even"
#     else:
#         return "Odd"
#
# print(odd_even(num))

# def show(n):
#     if(n == 0):
#         return
#     print(n)
#     show(n-1)
#
# show(5)



# num = int(input("Enter number:"))
#
# if( num % 2 == 0):
#     print(f"{num} is divisible")
# elif(num % 3 == 0):
#     print(f"{num} is divisible")
# elif( num % 5 ==0):
#     print(f"{num} is divisible")


# a = int(input("Enter the first number:"))
# b = int(input("Enter the second number:"))
# c = int(input("Enter the third number:"))
#
# if(a<=100 and b<=100 and c<=100):
#
#     if(a>b and a>c):
#         print("first number is largest", a)
#     elif(b>c):
#         print("second number is largest", b)
# else:
#         print("third number is largest", c)


# num = int(input("Enter the number: "))
#
# if(num % 2 == 0):
#     print(f"User input {num} number which is Even")
# else:
#     print(f"User input {num} number which is Odd")

# secret = "Babar"
# attempts = 0
#
# guess = ""
#
# while guess != secret:
#     guess = input("Enter the player name:")
#     attempts += 1
#
# print("correct guessed")
# print("total attempts", attempts)


# pi = 3.146575868565
# print(f"Answer is {pi:.2f}")

# info = {
#     "name" : "Ali",
#     "age" : 20
# }
# print(f"The name is {info['name']} and age is {info['age']}.")

# num1 = float(input("Enter the number: "))
# num2 = float(input("Enter the number: "))
#
# sums = num1 + num2
# minus = num1 - num2
# muliply = num1 * num2
#
# print(f"sums is {sums}.")
# print(f"minus is {minus}.")
# print(f"mutiply is {muliply:}.")

# letter = ''' Dear <NAME>,
# You are selected!
#  <DATE>" I'''
# print(letter.replace("<NAME>","Ali").replace("<DATE>", "02-04-2025"))

# while True:
#     num = int(input("Enter the numbers: "))
#     if num == 0:
#         print("Loop stop due to zero")
#         break

# for i in range(1,101):
#     if i % 3 != 0:
#         continue
#     print(i)

# for i in range(1,6):
#     if i ==3:
#         pass
#     else:
#         print(i)

# for num in range(1,21):
#     if num % 7 == 0:
#         break
#
#     if num % 3==0:
#         continue
#
#     if num % 2 == 0 and num < 10:
#         pass
#     print(num)

# check =  "find the space."
# print(check.find("d"))

# check =  "find the    space."
# print(check.replace("    ", " "))

# letter = "Dear Harry,\n\tThis python course is nice.\n\tThanks!"
# print(letter)

# choose = input("Enter the A or B: ")
# if (choose=="A"):
#     print("you entered A")
# elif(choose=="B"):
#     print("you entered B")

# num1 = int(input("Enter the number: "))
# num2 = int(input("Enter the number: "))
# num3 = int(input("Enter the number: "))
#
# if(num1%2==0):
#     print(f"{num1} Divisible by 2")
# elif(num2%3==0):
#     print(f"{num2} Divisible by 3")
# elif(num3%5==0):
#     print(f"{num3} Divisible by 5")

# num1 = int(input("Enter the number: "))
# num2 = int(input("Enter the number: "))
# num3 = int(input("Enter the number: "))
#
# if(num1 % 2==0):
#     print(f"{num1} is divisible by 2")
# elif(num1 % 3==0):
#     print(f"{num1} is divisible by 3")
# elif(num1 % 5==0):
#     print(f"{num1} is divisible by 5")
#
# if(num2 % 2==0):
#     print(f"{num2} is divisible by 2")
# elif(num2 % 3==0):
#     print(f"{num2} is divisible by 3")
# elif(num2 % 5==0):
#     print(f"{num2} is divisible by 5")
#
# if(num3 % 2==0):
#     print(f"{num3} is divisible by 2")
# elif(num3 % 3==0):
#     print(f"{num3} is divisible by 3")
# elif(num3% 5==0):
#     print(f"{num3} is divisible by 5")
#

# word1 = "Pakistan"
# print("P" in word1)

# print("Guess the player the name")
#
# secret = "Ali"
# attemps = 0
# guess = ""
# while guess != secret:
#     guess = input("Enter the player name: ")
#     attemps +=1
#
# print("You guessed")
# print(f"your attemps are {attemps}")

# for i in range(1,6):
#     print(i, end=" ")
#
# print("Abdul","Ahad", sep="-")
# print(27,0o4,2025, sep="/")
# print("ahad7609","gmail.com", sep="@")

# for i in range(1,6):
#     print("[" ,i, "]" ,sep="", end=" " )
#
# for i in range(1,4):
#     print("Option",i, end="|", sep=" ")

# fruits = []
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# fruits.append(input("Enter the fruit: "))
# print(fruits)

# marks = []
# marks.append(int(input("Enter the number of mark 1: ")))
# marks.append(int(input("Enter the number of mark 2: ")))
# marks.append(int(input("Enter the number of mark 3: ")))
# marks.append(int(input("Enter the number of mark 4: ")))
# marks.append(int(input("Enter the number of mark 5: ")))
# marks.append(int(input("Enter the number of mark 6: ")))
#
# marks.sort()
# print(marks)

# a = (7,0,8,0,0, 9)
# print(a.count(0))

# dict = {
#     "kese ho" : "hello",
#     "kia haal hai" : "how are you?",
# }
# meaning = input("Enter the word you want its: ")
# print(dict[meaning])

# s = set()
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# s.add(int(input("Enter the number: ")))
# print(s)

# s = set()
# s.add(18)
# s.add(18.0)
# s.add("18")
# print(s)

# dict = {}
# name1 = input("Enter name: ")
# lan1 = input("Enter language: ")
# dict.update({name1:lan1})
#
# name2 = input("Enter name: ")
# lan2 = input("Enter language: ")
# dict.update({name2:lan2})
#
# name3 = input("Enter name: ")
# lan3 = input("Enter language: ")
# dict.update({name3:lan3})
#
# name4 = input("Enter name: ")
# lan4 = input("Enter language: ")
# dict.update({name4:lan4})
# print(dict)

# p1 = "Make a lot of money"
# p2 = "buy now"
# p3 = "subscribe this"
# p4 = "click this"
# message = input("Enter your comment: ")
# if((p1 in message) or (p2 in message) or (p3 in message) or (p3 in message)):
#     print("This comment contain Spam messages.")
# else:
#     print("This message does not contain Spam messages.")

# username = input("Enter your username: ")
# if(len(username)<=10):
#     print("Yes, It's less than 10.")
# else:
#     print("No, It's not less than 10.")

# list = ["Ahad", "Ali", "Karrar", "Saif"]
# names  = input("Enter the name: ")
# if(names in list):
#     print("Name is in the list.")
# else:
#     print("Name is not in the list.")

# marks = int(input("Enter your mark: "))
# if(marks<=100 and marks>=90):
#     print("Grade is, EX")
# elif(marks<=90 and marks>=80):
#     print("Grade is, A")
# elif(marks<=80 and marks>=70):
#     print("Grade is, B")
# elif(marks<=70 and marks>=60):
#     print("Grade is, C")
# elif(marks<=60 and marks>=50):
#     print("Grade is, D")
# else:
#     print("Your marks is less than 50")

# post = "Hello ali how are you hope you are doing well."
# if("ali" in post):
#     print("ali name is in post.")
# else:
#     print("ali is not in post.")

# def is_prime(n):
#     if n <=1:
#         return False
#     for i  in range(2, int(n**0.5), +1):
#         if n % i== 0:
#             return False
#     return True
# print(is_prime(3))
# print(is_prime(1))
# print(is_prime(7))
# print(is_prime(9))
# print(is_prime(15))

# def count_vowels(text):
#     vowels = "aeiou"
#     count = 0
#     for i in text.lower():
#         if i in vowels:
#             count +=1
#     return count
# text = "hello how are you sir."
# message = count_vowels(text)
# print(message)
# while True:
#     op  = input("Enter the operation: ")
#     if op == "Exit":
#         print("Good by")
#         break
#
#     if op == "Root":
#         num = float(input("Enter the number: "))
#         if num < 0:
#             print("Can't devisible by 0 ")
#         else:
#             print(f"The root is {num ** 0.5}")
#
#     elif op == "+":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number:"))
#         print(f"The addition is {a  + b}")
#
#     elif op == "-":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#         print(f"The subtaction is {a - b}")
#
#     elif op == "*":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#         print(f"The multiplication is {a * b}")
#
#     elif op == "/":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#
#         if b == 0:
#             print("Can't devisible by 0")
#         else:
#             print(f"The devision is {a / b}")
#
#     elif op == "//":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#
#         if b == 0:
#             print("Can't devisible by 0")
#         else:
#             print(f"The devision is {a // b}")
#
#     elif op == "%":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#
#         if b == 0:
#             print("Can't devisible by 0")
#         else:
#             print(f"The modulus is {a % b}")
#
#     elif op == "power":
#         a = float(input("Enter the number: "))
#         b = float(input("Enter the number: "))
#         print(f"The power is {a ** b}")
#
#     else:
#         print("Invalid operation.")


# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))
# result = (a ** 2) + (2*a*b) + (b**2)
# print(f"The value is (a+b)**2 is: {result}")
# #####
# def calculate_square(a,b):
#     result = (a**2) + (2*a*b) + (b**2)
#     return result
# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))
#
# final_result  = calculate_square(a,b)
# print(f"The value of (a+b)**2 is: {final_result}")

# marks = []
# for i in range(1,7):
#     your_name = input("Enter your Name: ")
#     your_rollnumber = float(input("Your Roll Number: "))
#     subjects1_mark = float(input("Enter the mark of Math: "))
#     subjects2_mark = float(input("Enter the mark of Science: "))
#     subjects3_mark = float(input("Enter the mark of English: "))
#     subjects4_mark = float(input("Enter the mark of History: "))
#     subjects5_mark = float(input("Enter the mark of Computer: "))
#     subjects6_mark = float(input("Enter the mark of Physics: "))




# students = []
# num_students = int(input("Enter the number of students: "))
#
# for i in range(num_students):
#     print(f"\nEnter details for Student {i + 1}")
#     name = input("Student Name: ")
#     roll_number = input("Roll Number: ")
#
#     print("Enter marks out of 100 for:")
#     math = float(input("Math: "))
#     science = float(input("Science: "))
#     english = float(input("English: "))
#     history = float(input("History: "))
#     computer = float(input("Computer: "))
#     physical_education = float(input("Physical Education: "))
#
#     total = math + science + english + history + computer + physical_education
#     average = round(total / 6, 2)
#
#     # Assign grade
#     if average >= 95:
#         grade = "A+"
#     elif average >= 85:
#         grade = "A"
#     elif average >= 75:
#         grade = "B"
#     elif average >= 65:
#         grade = "C"
#     elif average >= 50:
#         grade = "D"
#     else:
#         grade = "F"
#
#     student = [name, roll_number, math, science, english, history, computer, physical_education, total, average, grade]
#     students.append(student)
#
# # Show result
# print("\n--- Student Performance Report ---")
# for student in students:
#     print(f"\nName: {student[0]}")
#     print(f"Roll Number: {student[1]}")
#     print("Marks:")
#     print(f"  Math: {student[2]}")
#     print(f"  Science: {student[3]}")
#     print(f"  English: {student[4]}")
#     print(f"  History: {student[5]}")
#     print(f"  Computer: {student[6]}")
#     print(f"  Physical Education: {student[7]}")
#     print(f"Total Marks: {student[8]}")
#     print(f"Average: {student[9]}")
#     print(f"Grade: {student[10]}")




# num_students = int(input("Enter number of students: "))
#
# for i in range(num_students):
#     print("\nEnter details for student", i + 1)
#
#     name = input("Enter your Name: ")
#     roll = input("Enter your Roll Number: ")
#
#     math = float(input("Math: "))
#     science = float(input("Science: "))
#     english = float(input("English: "))
#     history = float(input("History: "))
#     computer = float(input("Computer: "))
#     pe = float(input("Physical Education: "))
#
#     total = math + science + english + history + computer + pe
#     average = round(total / 6, 2)
#
#     if average >= 95:
#         grade = "A+"
#     elif average >= 85:
#         grade = "A"
#     elif average >= 75:
#         grade = "B"
#     elif average >= 65:
#         grade = "C"
#     elif average >= 50
#         grade = "D"
#     else:
#         grade = "F"
#
#     # ✨ Direct Print using variable names
#     print("\n--- Student Report ---")
#     print(f"Name: {name}")
#     print(f"Roll Number: {roll}")
#     print("Marks:")
#     print(f"  Math: {math}")
#     print(f"  Science: {science}")
#     print(f"  English: {english}")
#     print(f"  History: {history}")
#     print(f"  Computer: {computer}")
#     print(f"  Physical Education: {pe}")
#     print(f"Total Marks: {total}")
#     print(f"Average: {average}")
#     print(f"Grade is: {grade}")

# num = int(input("Enter the number: "))
# for i in range(1):
#     if i%2==0:
#         print(f"user input {num} that is Even")
#     else:
#         print(f"user input {num} that is Odd")


# guess = ""
# secret = "ali"
# attempt = 0
# while guess != secret:
#     guess = input("Enter the number: ")
#     attempt +=1
# print("you guessed")
# print(f"your attempts {attempt}")
# attempts = 0
# while True:
#     num = int(input("\nEnter the number: "))
#     attempts += 1
#     if num ==0:
#         print("zero find")
#         break
#     else:
#         print(f"you entered {num}")
# print(f"your attempts is {attempts}")

# for i in range(1,101):
#     if i%3==0:
#         print(f"It is {i} divisible by 3")
#     else:
#         continue

# for i in range(1,6):
#     if i == 3:
#         pass
#     else:
#         print(i)

# for i in range(1,21):
#     if i%7==0:
#         print(f"{i} is divisible by 7")
#         break
#     elif i%3==0:
#         continue
#     elif i%2==0 and i<10:
#         pass
#     else:
#         print(i)

# for i in range(1,6):
#     print(i,end=" ")

# for i in range(1,6):
#     print("[",i,"]",end=" ",sep="")

# for i in range(1,6):
#     print(f"[{i}]",end=" ")

# for i in range(1,4):
#     print("option",i,sep="",end="|")

# odd_num = []
# for i in range(1,101):
#     if i%2 !=0:
#         odd_num.append(i)
#
# print(odd_num)

# days = ['mon', 'tues', 'weds']
# upper_days = list(map(str.upper,days))
# print(upper_days)


# User se input lein (space-separated numbers)

# numbers = input("Enter numbers separated by space: ")
#
# # String ko list of integers me convert karein
# num_list = list(map(int, numbers.split()))
#
# # Built-in functions ka use
# total = sum(num_list)
# maximum = max(num_list)
# minimum = min(num_list)
#
# # Output
# print("Sum:", total)
# print("Max:", maximum)
# print("Min:", minimum)


# students = []
# num_studs = int(input("Enter the number of students: "))
# for i in range(num_studs):
#     print(f"\nEnter the details of student {i+1}")
#     name = input("Enter the name: ")
#     roll_num = int(input("Enter your roll number: "))
#     math = int(input("Enter Math number: "))
#     english = int(input("Enter English number: "))
#     computer = int(input("Enter Computer number: "))
#     physics = int(input("Enter Physics number: "))
#     pe = int(input("Enter Physical Education number: "))
#     history = int(input("Enter History number: "))
#     subject = {"math":math,
#                "english":english,
#                "computer":computer,
#                "physics":physics,
#                "physical education": pe,
#                "history":history
#                }
#
#     total = sum(subject.values())
#     average = round(total/len(subject))
#
#     if 95<=average<=100:
#         grade = "A+"
#     elif 85<=average<=94:
#         grade ="A"
#     elif 75<=average<=84:
#         grade = "B"
#     elif 65<=average<=74:
#         grade = "C"
#     elif 50<=average<=64:
#         grade = "D"
#     else:
#         grade = "F"
#
#     student = {
#         "Name":name,
#         "Roll Number":roll_num,
#         "Subjects":subject,
#         "Total":total,
#         "Average":average,
#         "Grade":grade
#     }
#
#     students.append(student)
#
# for s in students:
#
#         print()
#         print(f"Name: {s['Name']}")
#         print(f"Roll Number: {s['Roll Number']}")
#         print()
#         print("Subjects")
#         for subject in s['Subjects']:
#             print(f"{subject.title()}: {s['Subjects'][subject]}")
#         print(f"Total Marks: {s['Total']}")
#         print(f"Average: {s['Average']}")
#         print(f"Grade: {s['Grade']}")

# while True:
#     op = input("Enter the operations or type 'Exit' to skip: ")
#
#     if op == "Exit":
#         print("Good Bye!!")
#         break
#
#     try:
#         if op == "root":
#             num = float(input("Enter the number: "))
#             if num <0:
#                 print("Can't take negative number.")
#             else:
#                 print(f"The root is {pow(num,0.5)}")
#
#         elif op in ["+","-","*","/","//","%","root","power"]:
#             try:
#                 a = float(input("Enter the number: "))
#                 b = float(input("Enter the number: "))
#
#             except ValueError:
#                 print("invalid number entered.")
#                 continue
#
#             if op == "+":
#                 print(f"The sum is {a+b}")
#             elif op == "-":
#                 print(f"The subtraction is {a-b}")
#             elif op == "*":
#                 print(f"The multiplication is {a*b}")
#             elif op == "power":
#                 print(f"The power is {a**b}")
#             elif op == "/":
#                 if b == 0:
#                     print("Can't divide by 0")
#                 else:
#                     print(f"The divisio is {a/b}")
#             elif op == "//":
#                 if b == 0:
#                     print("Can't divide by 0")
#                 else:
#                     print(f"The floor division is {a//b}")
#             elif op == "%":
#                 if b==0:
#                     print("Can't divide by 0")
#                 else:
#                     print(f"The modulus is {a%b}")
#         else:
#             print("invalid operation")
#
#     except ValueError:
#         print("Enter numeric value")
#     except Exception as e:
#         print(f"Error occurred: {e}")



# secret = "Ali"
# attempts  = 0
# while True:
#     guess = input("Enter the player: ")
#     attempts+=1
#     if guess == secret:
#         print(f"You guessed {guess}")
#         print(f"Your attempts {attempts}")
#         break
#     else:
#         print("Entered wrong name.")

# secret = "ali"
# attempts = 0
# guess = ""
# while guess!=secret:
#     guess =input("Enter the player: ")
#     attempts+=1
#
#
# print(f"You guessed {guess}")
# print(f"your attempts {attempts}")


# num = int(input("Enter the number: "))
# for i in [num]:
#     if i%2==0:
#         print(f"num is even {num}")
#     else:
#         print(f"num is odd {num}")

# while True:
#     num = int(input("Enter the number: "))
#     if num ==0:
#         print(f"you Entered zero {num}")
#         break
#     else:
#         print(f"wrong number {num}")

# for i in range(1,101):
#     if i%3==0:
#         print(f"These are the numbers {i} that divisible by 3")
#     else:
#         continue

# for i in range(1,6):
#     if i == 3:
#         pass
#     else:
#         print(i)


# for i in range(1,21):
#     if i%7==0:
#         break
#     if i%3==0:
#         continue
#     if i%2==0 and i<10:
#         pass
#     print(i)

# for i in range(1,6):
#     print(i,end=" ")

# print("Abdul","Ahad",sep="-")
# print(2,3,2025,sep="/")
# print("abdul","gmail.com",sep="@")

# for i in range(1,6):
#     print("Option",i,sep="|",end=" ")

# num = list(range(1,101))
# even_nums = list(filter(lambda x:x%2==0,num ))
# print(even_nums)

# days = ["mon","tues","weds"]
# upper_days = list(map(str.upper,days))
# print(upper_days)

# str = "mango apple cherry"
# print(str.split())
# print(tuple(str.split()))
# print(set(str.split()))

# lists = list(range(1,11))
# print(sum(lists))
# print(max(lists))
# print(min(lists))

# print(abs(-42))

# numss = [32,45,80,50]
# checks = all(num>0 for num in numss)
# print(checks)

# def is_prime(n):
#     if n<1:
#         return False
#     for i in range(2,int(n**0.5)+1):
#         if n%i==0:
#             return False
#     return True
#
# print(is_prime(56))
# print(is_prime(2))
# print(is_prime(33))
# print(is_prime(6))

# def count_vowels(text):
#     vowels  = "aeiou"
#     count = 0
#     for char in text.lower():
#         if char in vowels:
#             count+=1
#     return count
#
# print(count_vowels("hello how are you all i am here with you."))

# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))
#
# result = a**2 + 2*a*b + b**2
# print(result)

# def calculate_square(a,b):
#     return a**2 + 2*a*b + b**2
# a = int(input("Enter the number: "))
# b = int(input("Enter the number: "))
#
# result = calculate_square(a,b)
# print(result)

# list1 = ['cat','dog']
# list2 = ['tiger','fox']
#
# print(f"{list1 + list2}")

# def table(num):
#     for i in range(1, 11):
#         print(f"{num} x {i} = {num * i}")
#
# # User se input lena
# n = int(input("Enter an integer: "))
#
# # Function call
# table(n)

"""
Simple Python Calculator Module
Provides basic arithmetic operations with error handling
"""

# print("Simple Calculator")
# print("Operations: +  -  *  /")

# Take input
# num1 = float(input("Enter first number: "))
# operator = input("Enter operator (+, -, *, /): ")
# num2 = float(input("Enter second number: "))
#
# # Perform calculation
# if operator == "+":
#     print(f"Result: {num1 + num2}")
# elif operator == "-":
#     print(f"Result: {num1 - num2}")
# elif operator == "*":
#     print(f"Result: {num1 * num2}")
# elif operator == "/":
#     if num2 != 0:
#         print(f"Result: {num1 / num2}")
#     else:
#         print("Error: Division by zero!")
# else:
#     print("Invalid operator!")




# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     def area(self):
#         return (22/7)* self.radius **2
#
#     def para(self):
#         return 2* (22/7)* self.radius
#
# c1 = Circle(22)
# print(c1.area())
# print(c1.para())


#####################################################################################

# class Student:
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks =marks
#
#     def get_avg(self):
#         return sum(self.marks)/len(self.marks)
#
#     def chk_grade(self):
#         avg = self.get_avg()
#         if avg>=90:
#             return "A+"
#         elif avg>=80:
#             return "B"
#         elif avg>=70:
#             return "C"
#         elif avg>=60:
#             return "D"
#         else:
#             return "F"
#
#     def display_result(self):
#         print(f"Student name: {self.name}")
#         print(f"Student marks: {self.marks}")
#         print(f"Student average: {self.get_avg()}")
#         print(f"Student grade: {self.chk_grade()}")
#
# stu1 = Student("Abdul Ahad",[76,76,87,88],)
# stu1.display_result()
# print()
# stu2 = Student("Azhar", [78,77,88,98])
# stu2.display_result()

####################################################################################

# class Rectangle:
#
#     def __init__(self,length =1,width=1):
#         self.length = length
#         self.width = width
#
#     def get_area(self):
#         return self.length*self.width
#
# area1 = Rectangle(5,6)
# print(area1.get_area())
#
# area2 = Rectangle()
# print(area2.get_area())

####################################################################################

# class Maxfind:
#     def __init__(self,number):
#         self.number = number
#
#     def max_num(self):
#         return max(self.number)
#
# nums = [88,83,88,98,76]
# find = Maxfind(nums)
# print(find.max_num())


# ------------------x-----------x-------------------------x---------------------------
# Q1
# import random
# count = 0
# while True:
#     choice = input("Roll the dice (y/n): ").lower()
#     count += 1
#     if choice== "y":
#         dice_1 = random.randint(1,8)
#         dice_2 = random.randint(1, 8)
#         print(f"({dice_1}),({dice_2})"), print(f"your count {count}.")
#     elif choice == "n":
#         print("Thanks for playing.")
#         break
#     else:
#         print("invalid choice")

# Q2
# import random
#
# number_gusser = random.randint(1,100)
# while True:
#     try:
#         user_input = int(input("Guess number under 1 to 100: "))
#
#         if user_input > number_gusser:
#             print(f"{user_input} is too high.")
#         elif user_input < number_gusser:
#             print(f"{user_input} is too low.")
#         else:
#             print(f"{user_input} is Right.")
#             break
#     except ValueError:
#         print("Invalid.")


# Q3
# import random
# emojis = {'r':'💎', 'p':'📄', 's':'✂'}
# choices = ('r','p','s')
#
# def get_user_choice():
#     while True:
#         user_input = input("Enter (r/p/s): ")
#         if user_input in choices:
#             return user_input
#         else:
#             print("Invalid!")
#
# def display_choices(user_input,computer_choice):
#     print(f"you choose {emojis[user_input]}")
#     print(f"computer choose {emojis[computer_choice]}")
#
# def  determine_winner(user_input,computer_choice):
#     if user_input == computer_choice:
#         print("Tie.")
#     elif (user_input == 'r' and computer_choice=='s') or (user_input == 's' and computer_choice=='p') or (user_input == 'p' and computer_choice=='r'):
#         print("You Won")
#     else:
#         print("you lost")
#
# def play_game():
#     while True:
#         user = get_user_choice()
#         computer_choice = random.choice(choices)
#         display_choices(user,computer_choice)
#         determine_winner(user,computer_choice)
#
#         should_counti = input("Enter y/n: ")
#         if should_counti=='n':
#             break
#
# play_game()

# num = int(input("Enter number: "))
# summ = 0
# for i in range(1, num+1):
#     summ += i
# if summ%2==0:
#     print(f"The sum of this {num} number is {summ} and it's Even")
# else:
#     print(f"The sum of this {num} number is {summ} and it's odd")

# password = "jskjdoife8r0283ur8359874359843r9oidjf9er@#@@$#%$&$%&^(*&"
# nums = 0
# words = 0
# spe = 0
# for i in password:
#     if i.isdigit():
#         nums += 1
#     elif i.isalpha():
#         words += 1
#     else:
#         spe += 1
#
# print(f"nums {nums} ",end="/"),print(f"alpha {words} ",end="/"),print(f"spe {spe} ")



# def multiply(a,b):
#     return a*b
# print(multiply("2",2))
# print((multiply(5,3)))




# -------------------------------------------------------

# import tkinter as tk
# from tkinter import messagebox
#
# # ------------------ DATA (Dictionary) ------------------
#
# duas_data = {
#     "problem": {
#         "arabic": "يَا مُجِيبُ",
#         "meaning": "O One who answers prayers",
#         "message": "Allah listens to those who call upon Him in difficulty."
#     },
#     "stress": {
#         "arabic": "لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللّٰهِ",
#         "meaning": "There is no power or strength except with Allah",
#         "message": "When you feel weak, rely completely on Allah."
#     },
#     "dua_acceptance": {
#         "arabic": "يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ",
#         "meaning": "O Ever-Living, O Sustainer, I seek help through Your mercy",
#         "message": "Allah’s mercy is greater than all problems."
#     },
#     "guidance": {
#         "arabic": "يَا هَادِي",
#         "meaning": "O Guide to the straight path",
#         "message": "Ask Allah when you feel lost or confused."
#     },
#     "fear": {
#         "arabic": "حَسْبِيَ اللّٰهُ لَا إِلٰهَ إِلَّا هُوَ",
#         "meaning": "Allah is sufficient for me",
#         "message": "Trust Allah; He is enough for you."
#     }
# }
#
# # ------------------ GUI FUNCTIONS ------------------
#
# def show_good_day():
#     messagebox.showinfo(
#         "Gratitude",
#         "Alhamdulillah!\n\nRemember: Gratitude in good times is also worship.\n\n"
#         "Dua:\nRabbi inni lima anzalta ilayya min khayrin faqeer"
#     )
#
# def show_options():
#     clear_window()
#
#     label = tk.Label(root, text="Choose what you are feeling:", font=("Arial", 12))
#     label.pack(pady=10)
#
#     create_button("I want relief from a problem", "problem")
#     create_button("I feel stress or anxiety", "stress")
#     create_button("I want my dua to be accepted", "dua_acceptance")
#     create_button("I want guidance", "guidance")
#     create_button("I feel fear or insecurity", "fear")
#
# def create_button(text, key):
#     btn = tk.Button(
#         root,
#         text=text,
#         width=35,
#         command=lambda: show_dua(key)
#     )
#     btn.pack(pady=5)
#
# def show_dua(key):
#     data = duas_data[key]
#     messagebox.showinfo(
#         "Islamic Reminder",
#         f"Arabic:\n{data['arabic']}\n\n"
#         f"Meaning:\n{data['meaning']}\n\n"
#         f"Reminder:\n{data['message']}"
#     )
#
# def clear_window():
#     for widget in root.winfo_children():
#         widget.destroy()
#
# # ------------------ MAIN WINDOW ------------------
#
# root = tk.Tk()
# root.title("Islamic Gratitude & Emotional Support App")
# root.geometry("420x400")
#
# title = tk.Label(
#     root,
#     text="Assalamu Alaikum 🌙\n\nGreeting Allah's creation is an act of worship.",
#     font=("Arial", 12),
#     justify="center"
# )
# title.pack(pady=20)
#
# question = tk.Label(
#     root,
#     text="How was your day today?",
#     font=("Arial", 11)
# )
# question.pack(pady=10)
#
# btn_good = tk.Button(
#     root,
#     text="Alhamdulillah – My day was good",
#     width=30,
#     command=show_good_day
# )
# btn_good.pack(pady=5)
#
# btn_bad = tk.Button(
#     root,
#     text="Not good / Stressful",
#     width=30,
#     command=show_options
# )
# btn_bad.pack(pady=5)
#
# root.mainloop()
