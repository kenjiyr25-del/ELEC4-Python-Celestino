# Name: KENJIMOR CELESTINO
# Section: IV-BSIT B
# Activity: P7 - Student Management System with Classes
# Date: 12-6-2026

# python3 set2/p7/p7_classes.py


# Class 1: Subject (a subject taught in a section)
class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title

    def display(self):
        print("Subject:", self.code, "-", self.title)


# Class 2: Student
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = 0          # private attribute (cannot be used directly outside the class)
        self.set_grade(grade)     # use the method so the grade is checked

    # read the private grade
    def get_grade(self):
        return self.__grade

    # change the private grade, but reject invalid values
    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print("  Invalid grade for", self.name, "->", new_grade, "(must be a number from 0 to 100)")
        return False

    # update the student's information
    def update_info(self, new_name, new_grade):
        self.name = new_name
        self.set_grade(new_grade)

    # display the student's information
    def display_info(self):
        print("ID:", self.student_id, "| Name:", self.name, "| Grade:", self.__grade)


# Class 3: Section (holds a Subject and many Student objects)
class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject    # a Subject object
        self.students = []        # a list of Student objects

    def add_student(self, student):
        self.students.append(student)

    # list all the students in this section
    def list_students(self):
        print("\nSection:", self.name)
        self.subject.display()
        print("Students:")
        for student in self.students:
            print("  ", end="")
            student.display_info()

    # average grade of the section
    def average_grade(self):
        total = 0
        for student in self.students:
            total += student.get_grade()
        return total / len(self.students)


# main program
subject = Subject("Elec 4", "Programming in Python")
section = Section("IV-BSIT B", subject)

# create 4 student objects and add them to the section
s1 = Student("23-LN-0001", "Knji Celestino", 91.5)
s2 = Student("23-LN-0002", "Maria Db", 88)
s3 = Student("23-LN-0003", "Jose NaBayani", 95)
s4 = Student("23-LN-0004", "Ana Ants", 85.75)

section.add_student(s1)
section.add_student(s2)
section.add_student(s3)
section.add_student(s4)

print("===== BEFORE UPDATE =====")
section.list_students()

# update one student
print("\n===== UPDATING MARIA DB =====")
s2.update_info("Maria Database", 92)

# try to set invalid grades (they are rejected)
print("\n===== TRYING INVALID GRADES =====")
s3.set_grade(150)
s3.set_grade("abc")
print("  Jose's grade is still:", s3.get_grade())

print("\n===== AFTER UPDATE =====")
section.list_students()
print("\nSection average grade:", round(section.average_grade(), 2))