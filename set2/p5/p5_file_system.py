"""
Name: KENJIMOR CELESTINO
Section: IV-BSIT B
Activity: P5 - Student Information File System
Date: 12-6-2026
"""


# python3 set2/p5/p5_file_system.py
# python3 p5_file_system.py


# storage
# FILENAME = "set2/p5/students.txt"
FILENAME = "students.txt"

# devider
DELIMITER = "|"

# Read records in file
def load_students():
    students = []
    try:
        # open the file for reading
        with open(FILENAME, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                # skip blank lines
                if not line:
                    continue
                # split the line into its 4 fields
                parts = line.split(DELIMITER)
                try:
                    if len(parts) != 4:
                        raise ValueError("wrong number of fields")
                    students.append({
                        "id": parts[0],
                        "name": parts[1],
                        "course": parts[2],
                        "average": float(parts[3]),
                    })
                except ValueError:
                    # the line is damaged, so skip it and keep going
                    print(f"  Skipped line {line_number}: bad record format.")
        print(f"Loaded {len(students)} record(s) from {FILENAME}.")
    except FileNotFoundError:
        # first run: no file yet, so continue with an empty list
        print(f"{FILENAME} not found. Starting with an empty list.")
    except OSError as error:
        print(f"Could not read {FILENAME}: {error}. Starting with an empty list.")
    return students


# Write all records back to the file (overwrites the old contents).
def save_students(students):
    try:
        # "w" mode replaces the whole file
        with open(FILENAME, "w") as file:
            for s in students:
                file.write(f"{s['id']}{DELIMITER}{s['name']}{DELIMITER}"
                           f"{s['course']}{DELIMITER}{s['average']:.2f}\n")
        print("Changes saved to file.")
    except OSError as error:
        print(f"Could not save to {FILENAME}: {error}")


# Add one record to the end of the file without rewriting the rest.
def append_student(student):
    try:
        # "a" mode adds to the end of the file
        with open(FILENAME, "a") as file:
            file.write(f"{student['id']}{DELIMITER}{student['name']}{DELIMITER}"
                       f"{student['course']}{DELIMITER}{student['average']:.2f}\n")
        print("Record saved to file.")
    except OSError as error:
        print(f"Could not save to {FILENAME}: {error}")



# Ask until the user enters non-empty text without the delimiter.
def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if not value:
            print("  Input cannot be empty.")
        elif DELIMITER in value:
            print(f"  The '{DELIMITER}' character is not allowed.")
        else:
            return value


# Ask until the user enters a number from 0 to 100.
def read_average(prompt):
    while True:
        try:
            value = float(input(prompt))
            if not 0 <= value <= 100:
                raise ValueError("out of range")
            return value
        except ValueError:
            # letters or an out-of-range number end up here
            print("  Invalid average. Enter a number from 0 to 100 (e.g. 89.5).")


# Look for a student by ID. Returns the record, or None if not found.
def find_student(students, student_id):
    for s in students:
        if s["id"].lower() == student_id.lower():
            return s
    return None


# Print one student record on a single line.
def print_student(s):
    print(f" ID: {s['id']} \n Name: {s['name']} \n "
          f"Course/Section: {s['course']} \n Average: {s['average']:.2f}\n")


# Menu 1: add a new student and save it to the file.
def add_student(students):
    student_id = read_text("Student ID: ")
    # do not allow two students with the same ID
    if find_student(students, student_id):
        print("  That ID already exists. Record not added.")
        return
    student = {
        "id": student_id,
        "name": read_text("Full name: "),
        "course": read_text("Course/Section: "),
        "average": read_average("General average (0-100): "),
    }
    students.append(student)
    append_student(student)


# Menu 2: show every student.
def display_all(students):
    if not students:
        print("No records yet.")
        return
    print(f"\n--- {len(students)} Student Record(s) ---")
    for s in students:
        print_student(s)


# Menu 3: search for a student by ID.
def search_student(students):
    student = find_student(students, read_text("Enter student ID to search: "))
    if student:
        print("Record found:")
        print_student(student)
    else:
        print("No student with that ID.")


# Menu 4: update a student's information and save the changes.
def update_student(students):
    student = find_student(students, read_text("Enter student ID to update: "))
    if not student:
        print("No student with that ID.")
        return
    print("Current record:")
    print_student(student)
    print("Press Enter to keep a current value.")

    # new name (Enter = keep the old one)
    new_name = input("New full name: ").strip()
    if new_name:
        if DELIMITER in new_name:
            print(f"  The '{DELIMITER}' character is not allowed. Name kept.")
        else:
            student["name"] = new_name

    # new course/section (Enter = keep the old one)
    new_course = input("New course/section: ").strip()
    if new_course:
        if DELIMITER in new_course:
            print(f"  The '{DELIMITER}' character is not allowed. Course kept.")
        else:
            student["course"] = new_course

    # new average (Enter = keep the old one), repeat until valid
    while True:
        new_average = input("New general average: ").strip()
        if not new_average:
            break
        try:
            value = float(new_average)
            if not 0 <= value <= 100:
                raise ValueError("out of range")
            student["average"] = value
            break
        except ValueError:
            print("  Invalid average. Enter a number from 0 to 100, or press Enter to skip.")

    # write the updated list back to the file
    save_students(students)



def main():
    # load the saved records when the program starts
    students = load_students()
    while True:
        print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search by ID")
        print("4. Update student")
        print("5. Exit")
        try:
            choice = input("Choose an option (1-5): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("jjk says: Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


# run the program only when this file is executed directly
if __name__ == "__main__":
    main()