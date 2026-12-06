# Name: KENJIMOR CELESTINO
# Section: IV-BSIT B
# Activity: P8 - Inheritance and Polymorphism
# Date: 12-6-2026

# python3 set2/p8/p8_inheritance.py

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hi, I am", self.name, "and I am", self.age, "years old.")


# Child class 1: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age) 
        self.course = course

    def introduce(self):
        print("Hi, I am " + self.name + ", a", self.age, "year old student taking", self.course + ".")


# Child class 2: Teacher inherits from Person
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)    # call the parent's __init__
        self.subject = subject

    def introduce(self):
        print("Good day! I am Professor", self.name + ". I teach", self.subject + ".")


# main program
people = [
    Person("Maria Database", 30),
    Student("Knji Celestino", 21, "BSIT"),
    Student("Ana Ants", 19, "BSCS"),
    Teacher("Garcia", 45, "Mathematics"),
    Teacher("Santos", 38, "Programming"),
]

# polymorphism: the same call introduce() gives a different output for each class
for person in people:
    person.introduce()


# EXPLANATION:
# This program shows inheritance because Student and Teacher are child classes of Person,
# so they get name and age from the parent through super().__init__() and add their own
# attributes (course and subject). It shows polymorphism because the objects are placed in
# one list and the loop calls introduce() on each one without checking its class. Each child
# class overrides introduce(), so the same method call gives a different output depending
# on the object (Person, Student or Teacher).