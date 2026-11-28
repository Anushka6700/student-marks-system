"""
Student Marks Management System
--------------------------------
Concepts used: list, dictionary, functions, loops,
               conditional statements, try/except
"""

# A list that stores all students.
# Each student is a dictionary like:
# {"roll": 1, "name": "Anushka", "marks": {"Python": 90, ...},
#  "total": 270, "percentage": 90.0, "grade": "A+"}
students = []

# Subjects every student is marked in (change these as you like)
SUBJECTS = ["Python", "Maths", "Web Dev" , "ECE" , "CS Fundamentals"]


# ---------- Helper functions ----------

def get_number(message, low, high):
    """Keep asking until the user types a valid number in the range."""
    while True:
        try:
            value = float(input(message))
            if low <= value <= high:
                return value
            print(f"  Please enter a number between {low} and {high}.")
        except ValueError:
            # Runs if the user types text instead of a number
            print("  Invalid input. Please enter a number.")


def get_roll(message):
    """Keep asking until the user types a valid whole number."""
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("  Invalid roll number. Please enter digits only.")


def calculate_grade(percentage):
    """Return a grade based on the percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def calculate_result(student):
    """Work out total, percentage and grade from the marks."""
    total = sum(student["marks"].values())
    percentage = total / len(SUBJECTS)  # each subject is out of 100
    student["total"] = total
    student["percentage"] = round(percentage, 2)
    student["grade"] = calculate_grade(percentage)


def find_student(roll):
    """Return the student with this roll number, or None if not found."""
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def print_student(student):
    """Print one student's details neatly."""
    print("-" * 40)
    print(f"Roll No    : {student['roll']}")
    print(f"Name       : {student['name']}")
    for subject, mark in student["marks"].items():
        print(f"  {subject:<10}: {mark}")
    print(f"Total      : {student['total']}")
    print(f"Percentage : {student['percentage']}%")
    print(f"Grade      : {student['grade']}")


def read_marks():
    """Ask for marks in every subject and return them as a dictionary."""
    marks = {}
    for subject in SUBJECTS:
        marks[subject] = get_number(f"  Marks in {subject} (0-100): ", 0, 100)
    return marks


# ---------- Main features ----------

def add_student():
    roll = get_roll("Enter roll number: ")
    if find_student(roll) is not None:
        print("  A student with this roll number already exists.")
        return
    name = input("Enter name: ").strip()
    student = {"roll": roll, "name": name, "marks": read_marks()}
    calculate_result(student)
    students.append(student)
    print("  Student added successfully!")


def view_students():
    if len(students) == 0:
        print("  No records yet.")
        return
    for student in students:
        print_student(student)
    print("-" * 40)


def search_student():
    roll = get_roll("Enter roll number to search: ")
    student = find_student(roll)
    if student is None:
        print("  Student not found.")
    else:
        print_student(student)


def update_student():
    roll = get_roll("Enter roll number to update: ")
    student = find_student(roll)
    if student is None:
        print("  Student not found.")
        return
    print("Enter the new marks:")
    student["marks"] = read_marks()
    calculate_result(student)
    print("  Record updated!")


def delete_student():
    roll = get_roll("Enter roll number to delete: ")
    student = find_student(roll)
    if student is None:
        print("  Student not found.")
    else:
        students.remove(student)
        print("  Record deleted.")


def show_topper_and_average():
    if len(students) == 0:
        print("  No records yet.")
        return
    # max() picks the student with the highest total
    topper = max(students, key=lambda s: s["total"])
    average = sum(s["percentage"] for s in students) / len(students)
    print(f"\nTopper        : {topper['name']} ({topper['percentage']}%)")
    print(f"Class average : {round(average, 2)}%")


# ---------- Menu ----------

def main():
    while True:
        print("\n===== Student Marks Management System =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Update marks")
        print("5. Delete student")
        print("6. Topper and class average")
        print("7. Exit")
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            show_topper_and_average()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("  Invalid choice. Please pick 1-7.")


# This line makes main() run only when you run this file directly
if __name__ == "__main__":
    main()