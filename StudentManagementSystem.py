# from abc import ABC, abstractmethod
# from datetime import date
#
# class Person(ABC):
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#
#     @abstractmethod
#     def display_info(self):
#         pass
#
# class Attendance:
#     def __init__(self,att_date,is_present):
#         self.date = att_date
#         self.is_present = is_present
#
# class Teacher(Person):
#     next_id = 1
#     def __init__(self,name,age):
#         super().__init__(name,age)
#         self.teacher_id = self.generate_id()
#
#     @classmethod
#     def generate_id(cls):
#         tid = f"T{cls.next_id}"
#         cls.next_id += 1
#         return tid
#
#     def display_info(self):
#         print(f"Teacher: {self.name}, ID: {self.teacher_id}, Age: {self.age}")
#
#
# class Course:
#     def __init__(self,name,teacher):
#         self.name = name
#         self.teacher = teacher
#         self.course_attendance_record = {}
#
#     def mark_attendance(self,student_id,is_present=True):
#         today = date.today()
#         if student_id not in self.course_attendance_record:
#             self.course_attendance_record[student_id] = []
#         self.course_attendance_record[student_id].append(Attendance(today,is_present))
#
#
# class Student(Person):
#     next_id = 101
#     def __init__(self,name,age):
#         super().__init__(name,age)
#         self.student_id = self.generate_id()
#         self.courses = []
#         self.student_attendance_record = {}
#
#     @classmethod
#     def generate_id(cls):
#         sid = f"S{cls.next_id}"
#         cls.next_id += 1
#         return sid
#
#     def add_course(self,course:Course):
#         if course not in self.courses:
#             self.courses.append(course)
#             self.student_attendance_record[course.name] = []
#             course.course_attendance_record[self.student_id] = []
#
#     def mark_attendance_all_courses(self,is_present=True):
#         today = date.today()
#         for c in self.courses:
#             self.student_attendance_record[c.name].append(Attendance(today,is_present))
#             c.course_attendance_record[self.student_id].append(Attendance(today,is_present))
#
#     def attendance_percentage(self,course_name):
#         if course_name not in self.student_attendance_record or not self.student_attendance_record[course_name]:
#             return 0
#         total = len(self.student_attendance_record[course_name])
#         present_count = sum(1 for a in self.student_attendance_record[course_name] if a.is_present)
#         return (present_count/total)*100
#
#     def display_info(self):
#         print(f"Name: {self.name}, ID: {self.student_id}")
#         for c in self.courses:
#             records = self.student_attendance_record[c.name]
#             total = len(records)
#             present_count = sum(1 for a in records if a.is_present)
#             perc = self.attendance_percentage(c.name)
#             print(f"Course: {c.name}, Teacher: {c.teacher.name},"
#                   f"Attendance: {perc:.1f}%, ({present_count}/{total} present)")
#
#             if records:
#                 print(" Dates:")
#                 for record in records:
#                     status = "Present" if record.is_present else "Absent"
#                     print(f"        {record.date} - {status}")
#             else:
#                 print(" No attendance record yet.")
#
# class StudentManagementSystem:
#     def __init__(self):
#         self.teachers=[
#             Teacher("Sir Ahmed", 40),
#             Teacher("Miss Sana", 35),
#             Teacher("Sir Bilal", 42),
#             Teacher("Miss Ayesha", 33),
#             Teacher("Sir Imran", 38)
#         ]
#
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
#     def add_student(self):
#         try:
#             name = input("Enter student name: ")
#             if not name.isalpha():
#                 raise ValueError
#         except:
#             print("Invalid name")
#             return
#         try:
#             age = int(input("Enter student age: "))
#         except:
#             print("Invalid, Enter number only")
#             return
#         student = Student(name,age)
#
#         print("\n Available Courses")
#         for i,c in enumerate(self.courses, start=1):
#             print(f"{i}. {c.name}, (Teacher: {c.teacher.name})")
#
#         select_number = input("Select courses only by course's index number (comma-separated, e.g., 1,3,5): ")
#         course_added = False
#         for num in select_number.split(","):
#             if num.strip().isdigit():
#                 idx = int(num.strip()) - 1
#                 if 0<= idx < len(self.courses):
#                     student.add_course(self.courses[idx])
#                     course_added = True
#                 else:
#                     print(f"Invalid number {num.strip()} Valid: 1-{len(self.courses)}")
#         if not course_added:
#             print(" No courses selected! Student not added.")
#             return
#
#         self.students.append(student)
#         print(f"Student {student.name} is added with ID {student.student_id}, Thanks.")
#
#     def show_all_students(self):
#         if not self.students:
#             print("sorry, student not found")
#             return
#         else:
#             print("\n---Our Students's List---")
#             for s in self.students:
#                 s.display_info()
#
#     def show_all_teacher(self):
#         print("\n---Teacher's List---")
#         for t in self.teachers:
#             t.display_info()
#
#     def mark_attendance(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id ==sid), None)
#         if not student:
#             print("Student not found")
#             return
#
#         choice= input(f"Was {student.name} present today in all courses? (yes/no): ").lower()
#         is_present = choice == "yes"
#         student.mark_attendance_all_courses(is_present)
#         print(f" Attendance updated for {student.name} in all enrolled courses. ")
#
#     def remove_student(self):
#         sid = input("Enter Student ID: ")
#         student = next((s for s in self.students if s.student_id==sid), None)
#         if not student:
#             print(" Student not found.")
#             return
#         confirm = input(f"Are you sure to remove {student.name}? (yes/no): ").lower()
#         if confirm=="yes":
#             self.students.remove(student)
#             print(f"Student {student.name}, {student.student_id} removed.")
#         else:
#             print("removal of student is cancelled.")
#
#     def total_student(self):
#         print(f"Total Students: {len(self.students)}")
#
# if __name__ == "__main__":
#     system = StudentManagementSystem()
#
#     while True:
#         print("\n====== STUDENT MANAGEMENT SYSTEM ======")
#         print("1. Add Student")
#         print("2. Show All Students")
#         print("3. Show All Teachers")
#         print("4. Mark Attendance (All Courses at Once)")
#         print("5. Remove Student")
#         print("6. Total Students")
#         print("7. Exit")
#         print("==========================================")
#
#         menu_choice = input("Enter your choice (1-7): ")
#
#         if menu_choice== "1":
#             system.add_student()
#         elif menu_choice== "2":
#             system.show_all_students()
#         elif menu_choice== "3":
#             system.show_all_teacher()
#         elif menu_choice == "4":
#             system.mark_attendance()
#         elif menu_choice == "5":
#             system.remove_student()
#         elif menu_choice == "6":
#             system.total_student()
#         elif menu_choice == "7":
#              print("Exit, Good bye.")
#              break
#         else:
#             print("Invalid choice. Please try again.")
#
#
#
#
#
