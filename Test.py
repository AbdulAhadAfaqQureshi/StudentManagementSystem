# '''Write a Python program to create a class representing a shopping cart.
# Include methods for adding and removing items, and calculating the total price.'''
# from functools import total_ordering

# from tabnanny import check


# class Shopcart:
#     def __init__(self):
#         self.item = 0
#
#     def add_item(self,name,price):
#         self.item += price
#         print(f"{name} is added {price}rs")
#
#     def remove_item(self,name,price):
#         self.item -= price
#         print(f"{name} is remove {price}rs")
#
#     def total_am(self):
#         return self.item
#
# shop = Shopcart()
# shop.add_item("Apple",32)
# shop.add_item("banana",33)
# print(f"Total know {shop.total_am()}")
# print()
# shop.remove_item("mango",30)
# shop.remove_item("orange",34)
# print(f"Total know {shop.total_am()}")

######################################3

# print("Get a 2$ discount on Wednesday")
# age =  int(input("Enter your age: "))
# if age>18:
#     print("12$ for adults,if today is Wednesday you can pay 10$")
# elif age<19:
#     print("8$ for childern, if today is Wednesday you can pay 6$")


#---------------------------------------------------------------------------------------
# class Items:
#     def __init__(self,name,category,bynow,price):
#         self.name = name
#         self.category = category
#         self.bynow = bynow
#         self.price = price
#
#     def info(self):
#         print(f"name is {self.name}")
#         print(f"category is {self.category}")
#         print(f"bynow is {self.bynow}")
#         print(f"price is {self.price}Pkr")
#
# class Property(Items):
#     def __init__(self,name,category,bynow,price,bedrooms,area,age):
#         super().__init__(name,category,bynow, price)
#         self.bedrooms = bedrooms
#         self.area = area
#         self.age = age
#
#     def info(self):
#         super().info()
#         print(f"bedrooms are {self.bedrooms}dd")
#         print(f"areas are {self.area}Sq")
#         print(f"age are {self.age}years")
#
# class Car(Items):
#     def __init__(self,name,category,bynow,price,registration,wof_data,engine_size):
#         super().__init__(name,category,bynow,price)
#         self.registration = registration
#         self.wof_data = wof_data
#         self.engine_size = engine_size
#
#     def info(self):
#         super().info()
#         print(f"registration is {self.registration}")
#         print(f"wof_data is {self.wof_data}")
#         print(f"engine_size is {self.engine_size}")
#
# class Household(Items):
#     def __init__(self,name,category,bynow,price,condition,picture):
#         super().__init__(name,category,bynow,price)
#         self.condition = condition
#         self.picture = picture
#
#     def info(self):
#         super().info()
#         print(f"condition is {self.condition}")
#         print(f"picture is {self.picture}")
#
#
# House = Property("Flat in karachi","Asset",True,25,4,"4x4",23)
# House.info()
# print()
# car = Car("Honda","car",False,55,"xl-2", "2024","3354")
# car.info()
# print()
# sofa = Household("sofa","household",True,32,"10/10","sofa.jpg")
# sofa.info()

# print(type(car.price))




# list_1 = ["karachi","isl","lahore","kpk"]
# # list_2 = ["karachi","isl","lahore","kpk","balochistan"]
# def check_size(list):
#     for i in list:
#         print(i,end=" ")
#
# check_size(list_1)

# def factorial_of(n):
#     fact = 1
#     for i in range(1,n+1):
#         fact *= i
#     print(fact)
# factorial_of(3)

# def converter(us):
#     pak_rs = us * 120
#     print(f"{us}USD =", f"{pak_rs}Rs")
# converter(1)

# any = int(input("Enter any number: "))
# def checks(n):
#     if n%2==0:
#         return "Even"
#     else:
#         return "Odd"
# print(checks(any))


# list_of_cities = ["karachi", "lahore","peshawer","Isl"]
# list_of_province = ["sindh", "punjab","balochistan","kpk"]

# converter = int(input("Enter the amount: "))
# def exchange(converter):
#     pak_rs = 360*converter
#     return f"{converter} US = {pak_rs} Rs"
#
# print(exchange(converter))


# def exchange(converter):
#     pak_rs = 360*converter
#     return f"{converter} US = {pak_rs} Rs"
#
# print(exchange(2))

#FOR Loops

# vowels = "aeiou"
# word = "education"
# find = 0
# for v in word:
#     if v in vowels:
#         find += 1
#
# print(f"total vowels in {word} is {find}")

# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact *= i
# print(fact)

# n = 7
# for i in n:
#     if i%2==0:
#         continue
#     else:
#         print(f"{n} is prime number.")


# -------------------------------
#  STUDENT MANAGEMENT SYSTEM (Improved Beginner Version)
# -------------------------------

# class Person:
#     """Base class for all persons"""
#     def __init__(self, name, age, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender
#
#     def show_info(self):
#         print(f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}")
#
#
# class Student(Person):
#     """Student class inheriting from Person"""
#     next_id = 100  # shared by all students
#
#     def __init__(self, name, age, gender, marks):
#         super().__init__(name, age, gender)
#         self.student_id = self.generate_id()
#         self._marks = marks  # encapsulated (protected) variable
#
#     # ---------- Class Method ----------
#     @classmethod
#     def generate_id(cls):
#         """Generates a unique student ID"""
#         student_id = f"S{cls.next_id}"
#         cls.next_id += 1
#         return student_id
#
#     # ---------- Encapsulation ----------
#     def get_marks(self):
#         return self._marks
#
#     def set_marks(self, marks):
#         """Setter ensures valid marks"""
#         if 0 <= marks <= 100:
#             self._marks = marks
#             print("✅ Marks updated successfully!")
#         else:
#             print("❌ Invalid marks! Must be between 0 and 100.")
#
#     # ---------- Grade Calculation ----------
#     def calculate_grade(self):
#         if self._marks >= 90:
#             return "A+"
#         elif self._marks >= 80:
#             return "A"
#         elif self._marks >= 70:
#             return "B"
#         elif self._marks >= 60:
#             return "C"
#         else:
#             return "F"
#
#     # ---------- Method Overriding ----------
#     def show_info(self):
#         super().show_info()
#         print(f"Student ID: {self.student_id}, Marks: {self._marks}, Grade: {self.calculate_grade()}")
#
#
# class Teacher(Person):
#     """Teacher class (for demonstration of inheritance)"""
#     def __init__(self, name, age, gender, subject):
#         super().__init__(name, age, gender)
#         self.subject = subject
#
#     def show_info(self):
#         super().show_info()
#         print(f"Subject: {self.subject}")
#
#
# class StudentManagementSystem:
#     """Main system class managing all students"""
#     def __init__(self):
#         self.students = []
#
#     def add_student(self):
#         """Takes user input and adds a new student"""
#         name = input("Enter student's name: ")
#         age = int(input("Enter student's age: "))
#         gender = input("Enter student's gender: ")
#         marks = int(input("Enter student's marks: "))
#         student = Student(name, age, gender, marks)
#         self.students.append(student)
#         print(f"✅ Student '{student.name}' added successfully with ID: {student.student_id}")
#
#     def show_all_students(self):
#         """Displays all students"""
#         if not self.students:
#             print("⚠️ No students in the system yet.")
#         else:
#             print("\n--- Student List ---")
#             for s in self.students:
#                 s.show_info()
#                 print("-" * 35)
#
#     def update_marks(self):
#         """Updates marks for a specific student"""
#         sid = input("Enter Student ID to update marks: ")
#         for s in self.students:
#             if s.student_id == sid:
#                 new_marks = int(input(f"Enter new marks for {s.name}: "))
#                 s.set_marks(new_marks)
#                 return
#         print("❌ Student not found.")
#
#     def remove_student(self):
#         """Removes a student by ID"""
#         sid = input("Enter Student ID to remove: ")
#         for s in self.students:
#             if s.student_id == sid:
#                 self.students.remove(s)
#                 print(f"🗑️ Student '{s.name}' removed successfully!")
#                 return
#         print("❌ Student not found.")
#
#     def search_student(self):
#         """Search student by ID or Name"""
#         keyword = input("Enter Student ID or Name to search: ").lower()
#         found = False
#         for s in self.students:
#             if keyword == s.student_id.lower() or keyword == s.name.lower():
#                 print("\n🎯 Student Found:")
#                 s.show_info()
#                 found = True
#                 break
#         if not found:
#             print("❌ Student not found.")
#
#     def sort_students(self):
#         """Sorts students by marks or name"""
#         choice = input("Sort by (1) Name or (2) Marks: ")
#         if choice == "1":
#             sorted_list = sorted(self.students, key=lambda s: s.name)
#         elif choice == "2":
#             sorted_list = sorted(self.students, key=lambda s: s.get_marks(), reverse=True)
#         else:
#             print("❌ Invalid choice.")
#             return
#
#         print("\n--- Sorted Students ---")
#         for s in sorted_list:
#             s.show_info()
#             print("-" * 35)
#
#     def show_class_performance(self):
#         """Displays average marks of all students"""
#         if not self.students:
#             print("⚠️ No students to analyze.")
#             return
#         total = sum(s.get_marks() for s in self.students)
#         avg = total / len(self.students)
#         print(f"📊 Class Average Marks: {avg:.2f}")
#
#     def total_students(self):
#         """Shows total number of students"""
#         print(f"👩‍🎓 Total Students: {len(self.students)}")
#
#     @staticmethod
#     def welcome_message():
#         print("\n🎓 Welcome to Student Management System 🎓")
#
#
# # -------------------------------
# #  MAIN PROGRAM LOOP
# # -------------------------------
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#     system.welcome_message()
#
#     while True:
#         print("\n------ MENU ------")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Update Marks")
#         print("4. Remove Student")
#         print("5. Search Student")
#         print("6. Sort Students")
#         print("7. Show Class Performance")
#         print("8. Total Students")
#         print("9. Exit")
#         choice = input("Enter your choice (1-9): ")
#
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.update_marks()
#         elif choice == "4":
#             system.remove_student()
#         elif choice == "5":
#             system.search_student()
#         elif choice == "6":
#             system.sort_students()
#         elif choice == "7":
#             system.show_class_performance()
#         elif choice == "8":
#             system.total_students()
#         elif choice == "9":
#             print("👋 Exiting the system. Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice. Please try again.")






# -------------------------------------
#  STUDENT MANAGEMENT SYSTEM (Enhanced Version)
# -------------------------------------

# class Person:
#     """Base class for all persons"""
#     def __init__(self, name, age, gender):
#         self.name = name
#         self.age = age
#         self.gender = gender
#
#     def show_info(self):
#         print(f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}")
#
#
# class Student(Person):
#     """Student class inheriting from Person"""
#     next_id = 100
#
#     def __init__(self, name, age, gender, marks):
#         super().__init__(name, age, gender)
#         self.student_id = self.generate_id()
#         self._marks = marks
#         self.courses = []  # list of enrolled courses
#
#     @classmethod
#     def generate_id(cls):
#         student_id = f"S{cls.next_id}"
#         cls.next_id += 1
#         return student_id
#
#     # ---------- Encapsulation ----------
#     def get_marks(self):
#         return self._marks
#
#     def set_marks(self, marks):
#         if 0 <= marks <= 100:
#             self._marks = marks
#             print("✅ Marks updated successfully!")
#         else:
#             print("❌ Invalid marks! Must be between 0 and 100.")
#
#     # ---------- Grade ----------
#     def calculate_grade(self):
#         if self._marks >= 90:
#             return "A+"
#         elif self._marks >= 80:
#             return "A"
#         elif self._marks >= 70:
#             return "B"
#         elif self._marks >= 60:
#             return "C"
#         else:
#             return "F"
#
#     # ---------- Course Management ----------
#     def enroll_course(self, course):
#         if course not in self.courses:
#             self.courses.append(course)
#             print(f"🎓 {self.name} enrolled in {course.course_name}")
#         else:
#             print("⚠️ Already enrolled in this course.")
#
#     def show_enrolled_courses(self):
#         if not self.courses:
#             print(f"📘 {self.name} is not enrolled in any course.")
#         else:
#             print(f"\n📘 {self.name}'s Enrolled Courses:")
#             for c in self.courses:
#                 print(f"   - {c.course_name} ({c.course_code}){' [Special]' if c.is_special else ''}")
#
#     def show_info(self):
#         super().show_info()
#         print(f"Student ID: {self.student_id}, Marks: {self._marks}, Grade: {self.calculate_grade()}")
#         self.show_enrolled_courses()
#
#
# class Teacher(Person):
#     """Teacher class"""
#     def __init__(self, name, age, gender, subject):
#         super().__init__(name, age, gender)
#         self.subject = subject
#
#     def show_info(self):
#         super().show_info()
#         print(f"Subject: {self.subject}")
#
#
# class Course:
#     """Course class"""
#     def __init__(self, course_name, course_code, is_special=False):
#         self.course_name = course_name
#         self.course_code = course_code
#         self.is_special = is_special
#
#     def mark_as_special(self):
#         self.is_special = True
#         print(f"🌟 {self.course_name} is now marked as a Special Course!")
#
#     def show_course_info(self):
#         tag = " (Special)" if self.is_special else ""
#         print(f"Course: {self.course_name} [{self.course_code}]{tag}")
#
#
# class Attendance:
#     """Attendance management system"""
#     def __init__(self):
#         self.records = {}  # {student_id: "Present"/"Absent"}
#
#     def mark_attendance(self, student_id, status):
#         if status.lower() in ("present", "absent"):
#             self.records[student_id] = status.capitalize()
#             print(f"📋 Attendance marked for {student_id}: {status.capitalize()}")
#         else:
#             print("❌ Invalid status! Use 'Present' or 'Absent'.")
#
#     def show_attendance(self):
#         if not self.records:
#             print("⚠️ No attendance records yet.")
#             return
#         print("\n📅 Attendance Report:")
#         for sid, status in self.records.items():
#             print(f"   {sid} → {status}")
#
#
# class StudentManagementSystem:
#     """Main system"""
#     def __init__(self):
#         self.students = []
#         self.courses = []
#         self.attendance = Attendance()
#
#     # ---------- Student Methods ----------
#     def add_student(self):
#         name = input("Enter student's name: ")
#         age = int(input("Enter student's age: "))
#         gender = input("Enter student's gender: ")
#         marks = int(input("Enter student's marks: "))
#         student = Student(name, age, gender, marks)
#         self.students.append(student)
#         print(f"✅ Student '{student.name}' added successfully with ID: {student.student_id}")
#
#     def show_all_students(self):
#         if not self.students:
#             print("⚠️ No students found.")
#         else:
#             print("\n--- Student List ---")
#             for s in self.students:
#                 s.show_info()
#                 print("-" * 40)
#
#     def update_marks(self):
#         sid = input("Enter Student ID to update marks: ")
#         for s in self.students:
#             if s.student_id == sid:
#                 new_marks = int(input(f"Enter new marks for {s.name}: "))
#                 s.set_marks(new_marks)
#                 return
#         print("❌ Student not found.")
#
#     def remove_student(self):
#         sid = input("Enter Student ID to remove: ")
#         for s in self.students:
#             if s.student_id == sid:
#                 self.students.remove(s)
#                 print(f"🗑️ Student '{s.name}' removed successfully!")
#                 return
#         print("❌ Student not found.")
#
#     def search_student(self):
#         keyword = input("Enter Student ID or Name to search: ").lower()
#         for s in self.students:
#             if keyword == s.student_id.lower() or keyword == s.name.lower():
#                 print("\n🎯 Student Found:")
#                 s.show_info()
#                 return
#         print("❌ Student not found.")
#
#     # ---------- Sorting / Analysis ----------
#     def sort_students(self):
#         choice = input("Sort by (1) Name or (2) Marks: ")
#         if choice == "1":
#             sorted_list = sorted(self.students, key=lambda s: s.name)
#         elif choice == "2":
#             sorted_list = sorted(self.students, key=lambda s: s.get_marks(), reverse=True)
#         else:
#             print("❌ Invalid choice.")
#             return
#
#         print("\n--- Sorted Students ---")
#         for s in sorted_list:
#             s.show_info()
#             print("-" * 40)
#
#     def show_class_performance(self):
#         if not self.students:
#             print("⚠️ No students to analyze.")
#             return
#         total = sum(s.get_marks() for s in self.students)
#         avg = total / len(self.students)
#         print(f"📊 Class Average Marks: {avg:.2f}")
#
#     def total_students(self):
#         print(f"👩‍🎓 Total Students: {len(self.students)}")
#
#     # ---------- Course Methods ----------
#     def add_course(self):
#         name = input("Enter course name: ")
#         code = input("Enter course code: ")
#         course = Course(name, code)
#         self.courses.append(course)
#         print(f"✅ Course '{name}' added successfully!")
#
#     def show_all_courses(self):
#         if not self.courses:
#             print("⚠️ No courses available.")
#             return
#         print("\n📚 All Courses:")
#         for c in self.courses:
#             c.show_course_info()
#
#     def mark_course_special(self):
#         code = input("Enter course code to mark as special: ")
#         for c in self.courses:
#             if c.course_code.lower() == code.lower():
#                 c.mark_as_special()
#                 return
#         print("❌ Course not found.")
#
#     def enroll_student_in_course(self):
#         sid = input("Enter Student ID: ")
#         code = input("Enter Course Code: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         course = next((c for c in self.courses if c.course_code.lower() == code.lower()), None)
#         if student and course:
#             student.enroll_course(course)
#         else:
#             print("❌ Invalid Student ID or Course Code.")
#
#     # ---------- Attendance Methods ----------
#     def mark_attendance(self):
#         sid = input("Enter Student ID: ")
#         status = input("Mark attendance (Present/Absent): ")
#         if any(s.student_id == sid for s in self.students):
#             self.attendance.mark_attendance(sid, status)
#         else:
#             print("❌ Invalid Student ID!")
#
#     def show_attendance(self):
#         self.attendance.show_attendance()
#
#     # ---------- Static ----------
#     @staticmethod
#     def welcome_message():
#         print("\n🎓 Welcome to the Enhanced Student Management System 🎓")
#
#
# # -------------------------------------
# #  MAIN PROGRAM LOOP
# # -------------------------------------
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#     system.welcome_message()
#
#     while True:
#         print("\n------ MAIN MENU ------")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Update Marks")
#         print("4. Remove Student")
#         print("5. Search Student")
#         print("6. Sort Students")
#         print("7. Show Class Performance")
#         print("8. Total Students")
#         print("9. Add Course")
#         print("10. Show All Courses")
#         print("11. Mark Course as Special")
#         print("12. Enroll Student in Course")
#         print("13. Mark Attendance")
#         print("14. Show Attendance")
#         print("15. Exit")
#         choice = input("Enter your choice (1-15): ")
#
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.update_marks()
#         elif choice == "4":
#             system.remove_student()
#         elif choice == "5":
#             system.search_student()
#         elif choice == "6":
#             system.sort_students()
#         elif choice == "7":
#             system.show_class_performance()
#         elif choice == "8":
#             system.total_students()
#         elif choice == "9":
#             system.add_course()
#         elif choice == "10":
#             system.show_all_courses()
#         elif choice == "11":
#             system.mark_course_special()
#         elif choice == "12":
#             system.enroll_student_in_course()
#         elif choice == "13":
#             system.mark_attendance()
#         elif choice == "14":
#             system.show_attendance()
#         elif choice == "15":
#             print("👋 Exiting the system. Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice. Try again.")









# from abc import ABC, abstractmethod
#
# # ---------- Class 1: Person (Abstract Base Class) ----------
# class Person(ABC):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @abstractmethod
#     def show_info(self):
#         """Must be implemented by all subclasses"""
#         pass
#
#
# # ---------- Class 2: Student ----------
# class Student(Person):
#     next_roll = 1  # for auto roll number generation
#
#     def __init__(self, name, age, marks):
#         super().__init__(name, age)
#         self.roll_number = Student.generate_roll_number()
#         self.marks = marks
#         self.courses = []
#         self.attendance = "Absent"
#
#     # ----------- Class Method -----------
#     @classmethod
#     def generate_roll_number(cls):
#         roll = f"R{cls.next_roll:03d}"
#         cls.next_roll += 1
#         return roll
#
#     # ----------- Static Method -----------
#     @staticmethod
#     def validate_marks(marks):
#         """Check if all marks are between 0 and 100"""
#         return all(0 <= m <= 100 for m in marks)
#
#     def calculate_average(self):
#         return sum(self.marks) / len(self.marks) if self.marks else 0
#
#     def mark_attendance(self, status):
#         self.attendance = status
#
#     def show_info(self):
#         print("\n------ Student Information ------")
#         print(f"Name        : {self.name}")
#         print(f"Age         : {self.age}")
#         print(f"Roll Number : {self.roll_number}")
#         print(f"Marks       : {self.marks}")
#         print(f"Average     : {self.calculate_average():.2f}")
#         print(f"Attendance  : {self.attendance}")
#         print("Enrolled Courses:")
#         if not self.courses:
#             print("  No courses enrolled.")
#         else:
#             for course in self.courses:
#                 print(f"  - {course.course_name} ({course.course_code})")
#         print("---------------------------------")
#
#
# # ---------- Class 3: Course ----------
# class Course:
#     def __init__(self, course_name, course_code, teacher):
#         self.course_name = course_name
#         self.course_code = course_code
#         self.teacher = teacher
#
#
# # ---------- Class 4: Enrollment ----------
# class Enrollment:
#     def enroll_student(self, student, course):
#         student.courses.append(course)
#
#
# # ---------- Class 5: ManagementSystem ----------
# class ManagementSystem:
#     def __init__(self):
#         self.students = []
#         self.courses = []
#         self.enrollment = Enrollment()
#         self.create_default_courses()
#
#     def create_default_courses(self):
#         """Create pre-defined course list"""
#         self.courses = [
#             Course("Mathematics", "M101", "Mr. Ali"),
#             Course("Computer Science", "CS102", "Ms. Sara"),
#             Course("English", "E103", "Mr. Ahmed"),
#             Course("Physics", "P104", "Ms. Fatima"),
#             Course("Urdu", "U105", "Mr. Hassan")
#         ]
#
#     def add_student(self):
#         name = input("Enter student name: ")
#         age = int(input("Enter student age: "))
#
#         marks = []
#         for i in range(3):
#             mark = int(input(f"Enter mark {i+1}: "))
#             marks.append(mark)
#
#         if not Student.validate_marks(marks):
#             print("❌ Invalid marks entered! Must be between 0–100.")
#             return
#
#         student = Student(name, age, marks)
#
#         print("\nAvailable Courses:")
#         for i, course in enumerate(self.courses, 1):
#             print(f"{i}. {course.course_name} - {course.teacher}")
#
#         while True:
#             choice = input("\nEnter course number to enroll (or 'done' to finish): ")
#             if choice.lower() == "done":
#                 break
#             if choice.isdigit() and 1 <= int(choice) <= len(self.courses):
#                 selected_course = self.courses[int(choice) - 1]
#                 self.enrollment.enroll_student(student, selected_course)
#                 print(f"Added course: {selected_course.course_name}")
#             else:
#                 print("Invalid choice. Try again.")
#
#         self.students.append(student)
#         print(f"\n✅ Student '{student.name}' added successfully with Roll: {student.roll_number}")
#
#     def show_all_students(self):
#         if not self.students:
#             print("\nNo students found.")
#         else:
#             for student in self.students:
#                 student.show_info()
#
#     def mark_attendance(self):
#         if not self.students:
#             print("\nNo students available to mark attendance.")
#             return
#
#         print("\n------ Mark Attendance ------")
#         for i, student in enumerate(self.students, 1):
#             print(f"{i}. {student.name} ({student.roll_number})")
#
#         while True:
#             choice = input("\nEnter student number to mark (or 'done' to finish): ")
#             if choice.lower() == "done":
#                 break
#             if choice.isdigit() and 1 <= int(choice) <= len(self.students):
#                 status = input("Enter 'P' for Present or 'A' for Absent: ").upper()
#                 if status == "P":
#                     self.students[int(choice) - 1].mark_attendance("Present")
#                 elif status == "A":
#                     self.students[int(choice) - 1].mark_attendance("Absent")
#                 else:
#                     print("Invalid input. Try again.")
#             else:
#                 print("Invalid choice. Try again.")
#
#         print("\n✅ Attendance marked successfully!")
#
#     def show_total_students(self):
#         print(f"\nTotal number of students: {len(self.students)}")
#
#     def show_class_performance(self):
#         if not self.students:
#             print("\nNo student records available.")
#             return
#
#         total_avg = 0
#         for s in self.students:
#             total_avg += s.calculate_average()
#         class_avg = total_avg / len(self.students)
#         print(f"\n📊 Class Average Marks: {class_avg:.2f}")
#
#
# # ---------- Main Program ----------
# if __name__ == "__main__":
#     system = ManagementSystem()
#
#     while True:
#         print("\n------ MAIN MENU ------")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Mark Attendance")
#         print("4. Show Class Performance")
#         print("5. Total Students")
#         print("6. Exit")
#
#         choice = input("Enter your choice (1-6): ")
#
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.mark_attendance()
#         elif choice == "4":
#             system.show_class_performance()
#         elif choice == "5":
#             system.show_total_students()
#         elif choice == "6":
#             print("👋 Exiting program... Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice! Please enter between 1–6.")





# ------------------------------


#-------------------------------
# from abc import ABC, abstractmethod
# from datetime import date
#
# # ==============================
# # Abstract Base Class
# # ==============================
# class Person(ABC):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @abstractmethod
#     def display_info(self):
#         pass
#
# # ==============================
# # Attendance Class
# # ==============================
# class Attendance:
#     def __init__(self, date, is_present):
#         self.date = date
#         self.is_present = is_present
#
# # ==============================
# # Teacher Class
# # ==============================
# class Teacher(Person):
#     next_id = 1
#
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.teacher_id = self.generate_id()
#
#     @classmethod
#     def generate_id(cls):
#         tid = f"T{cls.next_id}"
#         cls.next_id += 1
#         return tid
#
#     def display_info(self):
#         print(f"👨‍🏫 Teacher: {self.name}, ID: {self.teacher_id}, Age: {self.age}")
#
# # ==============================
# # Course Class
# # ==============================
# class Course:
#     def __init__(self, name, teacher):
#         self.name = name
#         self.teacher = teacher
#         self.attendance_record = {}  # key: student_id, value: list of Attendance objects
#
#     # Mark attendance for a student in this course
#     def mark_attendance(self, student_id, is_present=True):
#         today = date.today()
#         if student_id not in self.attendance_record:
#             self.attendance_record[student_id] = []
#         self.attendance_record[student_id].append(Attendance(today, is_present))
#
# # ==============================
# # Student Class
# # ==============================
# class Student(Person):
#     next_id = 101
#
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.student_id = self.generate_id()
#         self.courses = []  # List of Course objects
#         self.attendance_record = {}  # key: course_name, value: list of Attendance objects
#
#     @classmethod
#     def generate_id(cls):
#         sid = f"S{cls.next_id}"
#         cls.next_id += 1
#         return sid
#
#     # Enroll in a course
#     def add_course(self, course: Course):
#         if course not in self.courses:
#             self.courses.append(course)
#             self.attendance_record[course.name] = []
#             # Initialize in course attendance as well
#             course.attendance_record[self.student_id] = []
#
#     # Mark attendance for all enrolled courses at once
#     def mark_attendance_all_courses(self, is_present=True):
#         today = date.today()
#         for c in self.courses:
#             self.attendance_record[c.name].append(Attendance(today, is_present))
#             c.attendance_record[self.student_id].append(Attendance(today, is_present))
#
#     # Attendance percentage for a specific course
#     def attendance_percentage(self, course_name):
#         if course_name not in self.attendance_record or not self.attendance_record[course_name]:
#             return 0
#         total = len(self.attendance_record[course_name])
#         present_count = sum(1 for a in self.attendance_record[course_name] if a.is_present)
#         return (present_count / total) * 100
#
#     def display_info(self):
#         print(f"👩‍🎓 Name: {self.name}, ID: {self.student_id}")
#         for c in self.courses:
#             perc = self.attendance_percentage(c.name)
#             print(f"   📚 Course: {c.name}, Teacher: {c.teacher.name}, Attendance: {perc:.1f}%")
#
# # ==============================
# # Student Management System
# # ==============================
# class StudentManagementSystem:
#     def __init__(self):
#         # Teachers
#         self.teachers = [
#             Teacher("Sir Ahmed", 40),
#             Teacher("Miss Sana", 35),
#             Teacher("Sir Bilal", 42),
#             Teacher("Miss Ayesha", 33),
#             Teacher("Sir Imran", 38)
#         ]
#
#         # Courses
#         self.courses = [
#             Course("Math", self.teachers[0]),
#             Course("Physics", self.teachers[1]),
#             Course("Computer Science", self.teachers[2]),
#             Course("English", self.teachers[3]),
#             Course("History", self.teachers[4])
#         ]
#
#         self.students = []
#
#     # Add Student
#     def add_student(self):
#         name = input("Enter student name: ")
#         age = input("Enter student age: ")
#         student = Student(name, age)
#
#         print("\nAvailable Courses:")
#         for i, c in enumerate(self.courses, start=1):
#             print(f"{i}. {c.name} (Teacher: {c.teacher.name})")
#
#         selected_numbers = input("Select courses by number (comma-separated, e.g., 1,3,5): ")
#         for num in selected_numbers.split(","):
#             if num.strip().isdigit():
#                 idx = int(num.strip()) - 1
#                 if 0 <= idx < len(self.courses):
#                     student.add_course(self.courses[idx])
#
#         self.students.append(student)
#         print(f"✅ {student.name} added with ID {student.student_id}")
#
#     # Show All Students
#     def show_all_students(self):
#         if not self.students:
#             print("⚠️ No students found.")
#             return
#         print("\n--- Student List ---")
#         for s in self.students:
#             s.display_info()
#
#     # Show All Teachers
#     def show_all_teachers(self):
#         print("\n--- Teacher List ---")
#         for t in self.teachers:
#             t.display_info()
#
#     # Mark Attendance for a Student (all enrolled courses at once)
#     def mark_attendance(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("❌ Student not found.")
#             return
#
#         choice = input(f"Was {student.name} present today in all courses? (yes/no): ").lower()
#         is_present = choice == "yes"
#         student.mark_attendance_all_courses(is_present)
#         print(f"✅ Attendance updated for {student.name} in all enrolled courses.")
#
#     # Remove Student
#     def remove_student(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("❌ Student not found.")
#             return
#         confirm = input(f"Are you sure to remove {student.name}? (yes/no): ").lower()
#         if confirm == "yes":
#             self.students.remove(student)
#             print(f"🗑️ {student.name} removed successfully.")
#         else:
#             print("❎ Removal cancelled.")
#
#     # Total Students
#     def total_students(self):
#         print(f"👥 Total Students: {len(self.students)}")
#
# # ==============================
# # Main Menu
# # ==============================
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#
#     while True:
#         print("\n====== 🎓 STUDENT MANAGEMENT SYSTEM ======")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Show All Teachers")
#         print("4. Mark Attendance (All Courses at Once)")
#         print("5. Remove Student")
#         print("6. Total Students")
#         print("7. Exit")
#         print("==========================================")
#
#         choice = input("Enter your choice (1-7): ")
#
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.show_all_teachers()
#         elif choice == "4":
#             system.mark_attendance()
#         elif choice == "5":
#             system.remove_student()
#         elif choice == "6":
#             system.total_students()
#         elif choice == "7":
#             print("👋 Exiting the system. Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice. Please try again.")






#cccccccccccccccccccccccccccccccccccccccccccc

# from abc import ABC, abstractmethod
# from datetime import date, datetime
# import re  # sirf date validate karne ke liye
#
# # ==============================
# # Abstract Base Class
# # ==============================
# class Person(ABC):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     @abstractmethod
#     def display_info(self):
#         pass
#
# # ==============================
# # Attendance Class
# # ==============================
# class Attendance:
#     def __init__(self, date, is_present):
#         self.date = date
#         self.is_present = is_present
#
# # ==============================
# # Teacher Class
# # ==============================
# class Teacher(Person):
#     next_id = 1
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.teacher_id = self.generate_id()
#     @classmethod
#     def generate_id(cls):
#         tid = f"T{cls.next_id:03d}"  # T001, T002...
#         cls.next_id += 1
#         return tid
#     def display_info(self):
#         print(f"Teacher: {self.name}, ID: {self.teacher_id}, Age: {self.age}")
#
# # ==============================
# # Course Class
# # ==============================
# class Course:
#     def __init__(self, name, teacher):
#         self.name = name
#         self.teacher = teacher
#         self.attendance_record = {} # key: student_id, value: list of Attendance objects
#
#     # NAYA FEATURE: Manual date daal sakte ho
#     def mark_attendance(self, student_id, is_present=True, custom_date=None):
#         if custom_date is None:
#             attend_date = date.today()
#         else:
#             # YYYY-MM-DD format expect karega
#             try:
#                 attend_date = datetime.strptime(custom_date, "%Y-%m-%d").date()
#             except:
#                 print("Invalid date format! Using today.")
#                 attend_date = date.today()
#
#         if student_id not in self.attendance_record:
#             self.attendance_record[student_id] = []
#         self.attendance_record[student_id].append(Attendance(attend_date, is_present))
#
# # ==============================
# # Student Class
# # ==============================
# class Student(Person):
#     next_id = 101
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.student_id = self.generate_id()
#         self.courses = []
#         self.attendance_record = {}
#
#     @classmethod
#     def generate_id(cls):
#         sid = f"S{cls.next_id:03d}"  # S101, S102...
#         cls.next_id += 1
#         return sid
#
#     def add_course(self, course: Course):
#         if course not in self.courses:
#             self.courses.append(course)
#             self.attendance_record[course.name] = []
#             course.attendance_record[self.student_id] = []
#
#     def mark_attendance_all_courses(self, is_present=True, custom_date=None):
#         for c in self.courses:
#             self.attendance_record[c.name].append(Attendance(custom_date or date.today(), is_present))
#             c.mark_attendance(self.student_id, is_present, custom_date)  # yahan custom date pass
#
#     def attendance_percentage(self, course_name):
#         if course_name not in self.attendance_record or not self.attendance_record[course_name]:
#             return 0
#         total = len(self.attendance_record[course_name])
#         present_count = sum(1 for a in self.attendance_record[course_name] if a.is_present)
#         return (present_count / total) * 100
#
#     def display_info(self):
#         print(f"Name: {self.name}, ID: {self.student_id}")
#         for c in self.courses:
#             perc = self.attendance_percentage(c.name)
#             print(f" Course: {c.name}, Teacher: {c.teacher.name}, Attendance: {perc:.1f}%")
#
# # ==============================
# # Student Management System
# # ==============================
# class StudentManagementSystem:
#     def __init__(self):
#         self.teachers = [
#             Teacher("Sir Ahmed", 40),
#             Teacher("Miss Sana", 35),
#             Teacher("Sir Bilal", 42),
#             Teacher("Miss Ayesha", 33),
#             Teacher("Sir Imran", 38)
#         ]
#         self.courses = [
#             Course("Math", self.teachers[0]),
#             Course("Physics", self.teachers[1]),
#             Course("Computer Science", self.teachers[2]),
#             Course("English", self.teachers[3]),
#             Course("History", self.teachers[4])
#         ]
#         self.students = []
#
#     def add_student(self):
#         name = input("Enter student name: ")
#         age = input("Enter student age: ")
#         student = Student(name, age)
#         print("\nAvailable Courses:")
#         for i, c in enumerate(self.courses, start=1):
#             print(f"{i}. {c.name} (Teacher: {c.teacher.name})")
#         selected_numbers = input("Select courses by number (comma-separated, e.g., 1,3,5): ")
#         for num in selected_numbers.split(","):
#             if num.strip().isdigit():
#                 idx = int(num.strip()) - 1
#                 if 0 <= idx < len(self.courses):
#                     student.add_course(self.courses[idx])
#         self.students.append(student)
#         print(f"{student.name} added with ID {student.student_id}")
#
#     def show_all_students(self):
#         if not self.students:
#             print("No students found.")
#             return
#         print("\n--- Student List ---")
#         for s in self.students:
#             s.display_info()
#
#     def show_all_teachers(self):
#         print("\n--- Teacher List ---")
#         for t in self.teachers:
#             t.display_info()
#
#     # NAYA: Manual Date wala Attendance
#     def mark_attendance_with_date(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("Student not found.")
#             return
#
#         date_input = input("Enter date (YYYY-MM-DD) ya Enter for today: ")
#         custom_date = date_input.strip() if date_input.strip() else None
#
#         choice = input(f"Was {student.name} present on {custom_date or 'today'}? (yes/no): ").lower()
#         is_present = choice == "yes"
#
#         student.mark_attendance_all_courses(is_present, custom_date)
#         print(f"Attendance marked for {custom_date or 'today'}!")
#
#     def remove_student(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("Student not found.")
#             return
#         confirm = input(f"Are you sure to remove {student.name}? (yes/no): ").lower()
#         if confirm == "yes":
#             self.students.remove(student)
#             print(f"{student.name} removed successfully.")
#         else:
#             print("Removal cancelled.")
#
#     def total_students(self):
#         print(f"Total Students: {len(self.students)}")
#
# # ==============================
# # Main Menu
# # ==============================
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#     while True:
#         print("\n====== STUDENT MANAGEMENT SYSTEM ======")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Show All Teachers")
#         print("4. Mark Attendance (Today - All Courses)")
#         print("5. Mark Attendance (Custom Date)")   # <-- YEHI NAYA HAI
#         print("6. Remove Student")
#         print("7. Total Students")
#         print("8. Exit")
#         print("==========================================")
#         choice = input("Enter your choice (1-8): ")
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.show_all_teachers()
#         elif choice == "4":
#             sid = input("Enter Student ID: ")
#             student = next((s for s in self.students if s.student_id == sid), None)
#             if student:
#                 student.mark_attendance_all_courses(choice == "yes")
#                 print("Attendance updated!")
#         elif choice == "5":
#             system.mark_attendance_with_date()   # sirf yeh add kiya
#         elif choice == "6":
#             system.remove_student()
#         elif choice == "7":
#             system.total_students()
#         elif choice == "8":
#             print("Exiting the system. Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please try again.")


# 0000000000000000000000000000000000000000000000000000000000000000


# from abc import ABC, abstractmethod
# from datetime import date
#
# # ==============================
# # Abstract Base Class
# # ==============================
# class Person(ABC):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     @abstractmethod
#     def display_info(self):
#         pass
#
#
# # ==============================
# # Attendance Class
# # ==============================
# class Attendance:
#     def __init__(self, date, is_present):
#         self.date = date
#         self.is_present = is_present
#
#
# # ==============================
# # Teacher Class
# # ==============================
# class Teacher(Person):
#     next_id = 1
#
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.teacher_id = self.generate_id()
#
#     @classmethod
#     def generate_id(cls):
#         tid = f"T{cls.next_id}"
#         cls.next_id += 1
#         return tid
#
#     def display_info(self):
#         print(f"👨‍🏫 Teacher: {self.name}, ID: {self.teacher_id}, Age: {self.age}")
#
#
# # ==============================
# # Course Class
# # ==============================
# class Course:
#     def __init__(self, name, teacher):
#         self.name = name
#         self.teacher = teacher
#         self.attendance_record = {}  # key: student_id, value: list of Attendance objects
#
#     # Mark attendance for a student in this course
#     def mark_attendance(self, student_id, is_present=True):
#         today = date.today()
#         if student_id not in self.attendance_record:
#             self.attendance_record[student_id] = []
#         self.attendance_record[student_id].append(Attendance(today, is_present))
#
#
# # ==============================
# # Student Class
# # ==============================
# class Student(Person):
#     next_id = 101
#
#     def __init__(self, name, age):
#         super().__init__(name, age)
#         self.student_id = self.generate_id()
#         self.courses = []  # List of Course objects
#         self.attendance_record = {}  # key: course_name, value: list of Attendance objects
#
#     @classmethod
#     def generate_id(cls):
#         sid = f"S{cls.next_id}"
#         cls.next_id += 1
#         return sid
#
#     # Enroll in a course
#     def add_course(self, course: Course):
#         if course not in self.courses:
#             self.courses.append(course)
#             self.attendance_record[course.name] = []
#             # Initialize in course attendance as well
#             course.attendance_record[self.student_id] = []
#
#     # Mark attendance for all enrolled courses at once
#     def mark_attendance_all_courses(self, is_present=True):
#         today = date.today()
#         for c in self.courses:
#             self.attendance_record[c.name].append(Attendance(today, is_present))
#             c.attendance_record[self.student_id].append(Attendance(today, is_present))
#
#     # Attendance percentage for a specific course
#     def attendance_percentage(self, course_name):
#         if course_name not in self.attendance_record or not self.attendance_record[course_name]:
#             return 0
#         total = len(self.attendance_record[course_name])
#         present_count = sum(1 for a in self.attendance_record[course_name] if a.is_present)
#         return (present_count / total) * 100
#
#     # 📊 Display student details with attendance records and dates
#     def display_info(self):
#         print(f"👩‍🎓 Name: {self.name}, ID: {self.student_id}")
#         for c in self.courses:
#             records = self.attendance_record[c.name]
#             total = len(records)
#             present_count = sum(1 for a in records if a.is_present)
#             perc = self.attendance_percentage(c.name)
#
#             print(f"   📚 Course: {c.name}, Teacher: {c.teacher.name}, "
#                   f"Attendance: {perc:.1f}% ({present_count}/{total} Present)")
#
#             # 🗓️ Show detailed attendance dates
#             if records:
#                 print("      Dates:")
#                 for record in records:
#                     status = "✅ Present" if record.is_present else "❌ Absent"
#                     print(f"         {record.date} - {status}")
#             else:
#                 print("      No attendance record yet.")
#
#
# # ==============================
# # Student Management System
# # ==============================
# class StudentManagementSystem:
#     def __init__(self):
#         # Teachers
#         self.teachers = [
#             Teacher("Sir Ahmed", 40),
#             Teacher("Miss Sana", 35),
#             Teacher("Sir Bilal", 42),
#             Teacher("Miss Ayesha", 33),
#             Teacher("Sir Imran", 38)
#         ]
#
#         # Courses
#         self.courses = [
#             Course("Math", self.teachers[0]),
#             Course("Physics", self.teachers[1]),
#             Course("Computer Science", self.teachers[2]),
#             Course("English", self.teachers[3]),
#             Course("History", self.teachers[4])
#         ]
#
#         self.students = []
#
#     # Add Student
#     def add_student(self):
#         name = input("Enter student name: ")
#         age = input("Enter student age: ")
#         student = Student(name, age)
#
#         print("\nAvailable Courses:")
#         for i, c in enumerate(self.courses, start=1):
#             print(f"{i}. {c.name} (Teacher: {c.teacher.name})")
#
#         selected_numbers = input("Select courses by number (comma-separated, e.g., 1,3,5): ")
#         for num in selected_numbers.split(","):
#             if num.strip().isdigit():
#                 idx = int(num.strip()) - 1
#                 if 0 <= idx < len(self.courses):
#                     student.add_course(self.courses[idx])
#
#         self.students.append(student)
#         print(f"✅ {student.name} added with ID {student.student_id}")
#
#     # Show All Students
#     def show_all_students(self):
#         if not self.students:
#             print("⚠️ No students found.")
#             return
#         print("\n--- Student List ---")
#         for s in self.students:
#             s.display_info()
#
#     # Show All Teachers
#     def show_all_teachers(self):
#         print("\n--- Teacher List ---")
#         for t in self.teachers:
#             t.display_info()
#
#     # Mark Attendance for a Student (all enrolled courses at once)
#     def mark_attendance(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("❌ Student not found.")
#             return
#
#         choice = input(f"Was {student.name} present today in all courses? (yes/no): ").lower()
#         is_present = choice == "yes"
#         student.mark_attendance_all_courses(is_present)
#         print(f"✅ Attendance updated for {student.name} in all enrolled courses.")
#
#     # Remove Student
#     def remove_student(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id == sid), None)
#         if not student:
#             print("❌ Student not found.")
#             return
#         confirm = input(f"Are you sure to remove {student.name}? (yes/no): ").lower()
#         if confirm == "yes":
#             self.students.remove(student)
#             print(f"🗑️ {student.name} removed successfully.")
#         else:
#             print("❎ Removal cancelled.")
#
#     # Total Students
#     def total_students(self):
#         print(f"👥 Total Students: {len(self.students)}")
#
#
# # ==============================
# # Main Menu
# # ==============================
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#
#     while True:
#         print("\n====== 🎓 STUDENT MANAGEMENT SYSTEM ======")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Show All Teachers")
#         print("4. Mark Attendance (All Courses at Once)")
#         print("5. Remove Student")
#         print("6. Total Students")
#         print("7. Exit")
#         print("==========================================")
#
#         choice = input("Enter your choice (1-7): ")
#
#         if choice == "1":
#             system.add_student()
#         elif choice == "2":
#             system.show_all_students()
#         elif choice == "3":
#             system.show_all_teachers()
#         elif choice == "4":
#             system.mark_attendance()
#         elif choice == "5":
#             system.remove_student()
#         elif choice == "6":
#             system.total_students()
#         elif choice == "7":
#             print("👋 Exiting the system. Goodbye!")
#             break
#         else:
#             print("❌ Invalid choice. Please try again.")
