#Karen Roman
#CIS261
#WK10 VIBE Coding

from datetime import datetime
import math


FILE_NAME = "student_grades.txt"


class Student:
    """Store one student's scores and calculated grade information."""

    def __init__(self, name, student_id, test_scores):
        self.name = name
        self.student_id = student_id
        self.test_scores = test_scores
        self.average = calculate_average(test_scores)
        self.letter_grade = calculate_letter_grade(self.average)


def calculate_average(test_scores):
    """Return the average of a student's test scores."""
    return sum(test_scores) / len(test_scores)


def calculate_letter_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def prompt_for_text(prompt):
    """Ask for non-empty text that can safely be stored in the file format."""
    while True:
        value = input(prompt).strip()
        if not value:
            print("This field cannot be empty. Please try again.")
        elif "|" in value:
            print("Please do not use the | character.")
        else:
            return value


def prompt_for_score(test_number):
    """Ask for a numeric test score between 0 and 100."""
    while True:
        value = input(f"Enter Test {test_number} score (0-100): ").strip()
        try:
            score = float(value)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if math.isfinite(score) and 0 <= score <= 100:
            return score
        print("Test scores must be between 0 and 100.")


def add_student(students):
    """Prompt for student details and add a Student object to the list."""
    print("\nAdd a Student")
    print("-" * 50)
    name = prompt_for_text("Enter student name: ")
    student_id = prompt_for_text("Enter student ID: ")
    test_scores = [prompt_for_score(number) for number in range(1, 4)]
    students.append(Student(name, student_id, test_scores))
    print(f"Student record added for {name}.")


def display_students(students):
    """Display every student in a formatted table."""
    print("\nStudent Records")
    print(f"Date: {datetime.now().strftime('%m/%d/%Y')}")
    print("=" * 50)
    if not students:
        print("There are no student records to display.")
        print("-" * 50)
        return

    print(
        f"{'Name':<18} {'ID':<12} {'Test 1':>7} {'Test 2':>7} "
        f"{'Test 3':>7} {'Average':>8} {'Grade':>5}"
    )
    print("-" * 70)
    for student in students:
        print(
            f"{student.name:<18} {student.student_id:<12} "
            f"{student.test_scores[0]:>7.2f} {student.test_scores[1]:>7.2f} "
            f"{student.test_scores[2]:>7.2f} {student.average:>8.2f} "
            f"{student.letter_grade:>5}"
        )
    print("-" * 70)


def display_class_statistics(students):
    """Calculate and display the highest, lowest, and class averages."""
    print("\nClass Statistics")
    print(f"Date: {datetime.now().strftime('%m/%d/%Y')}")
    print("=" * 50)
    if not students:
        print("Class statistics are unavailable because there are no students.")
        print("-" * 50)
        return

    highest = max(students, key=lambda student: student.average)
    lowest = min(students, key=lambda student: student.average)
    class_average = calculate_average(
        [student.average for student in students]
    )
    print(f"Highest average: {highest.average:.2f} ({highest.name})")
    print(f"Lowest average:  {lowest.average:.2f} ({lowest.name})")
    print(f"Class average:   {class_average:.2f}")
    print("-" * 50)


def search_student(students):
    """Find and display students whose names match without case sensitivity."""
    print("\nSearch for a Student")
    print(f"Date: {datetime.now().strftime('%m/%d/%Y')}")
    print("-" * 50)
    search_name = input("Enter the name to search for: ").strip()
    while not search_name:
        print("Search name cannot be empty. Please try again.")
        search_name = input("Enter the name to search for: ").strip()
    search_name = search_name.casefold()
    matches = [
        student for student in students
        if search_name in student.name.casefold()
    ]
    if not matches:
        print("No matching students were found.")
        return

    display_students(matches)


def save_students(students):
    """Save all student records and report file-operation errors."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                # repr() keeps enough digits to recreate each float exactly.
                scores = "|".join(repr(score) for score in student.test_scores)
                file.write(
                    f"{student.name}|{student.student_id}|{scores}|"
                    f"{repr(student.average)}|{student.letter_grade}\n"
                )
    except OSError as error:
        print(f"Could not save student records: {error}")
        return False

    print(f"Student records saved to {FILE_NAME}.")
    return True


def load_students():
    """Load records; return None if the file cannot be read safely."""
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                record = line.strip()
                if not record:
                    continue
                fields = record.split("|")
                if len(fields) != 7:
                    print(
                        f"Warning: Skipping invalid record on line "
                        f"{line_number}."
                    )
                    continue

                try:
                    name = fields[0].strip()
                    student_id = fields[1].strip()
                    scores = [float(value) for value in fields[2:5]]
                    if (
                        not name
                        or not student_id
                        or any(
                            not math.isfinite(score) or score < 0 or score > 100
                            for score in scores
                        )
                    ):
                        raise ValueError
                except ValueError:
                    print(
                        f"Warning: Skipping invalid record on line "
                        f"{line_number}."
                    )
                    continue

                students.append(Student(name, student_id, scores))
    except FileNotFoundError:
        print(f"No saved records found. A new {FILE_NAME} will be created.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")
        return None
    else:
        print(f"Loaded {len(students)} student record(s) from {FILE_NAME}.")

    return students


def display_menu():
    """Display the dated main menu."""
    print("\nSTUDENT GRADE CALCULATOR")
    print(f"Date: {datetime.now().strftime('%m/%d/%Y')}")
    print("=" * 50)
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")
    print("-" * 50)
    print("Type ESC at the menu to save and exit.")


def main():
    """Load saved data and control the menu until the user exits."""
    students = load_students()
    if students is None:
        print(
            "The program cannot continue safely because the existing records "
            "could not be read. No file was changed."
        )
        return

    while True:
        display_menu()
        choice = input("Choose an option: ").strip().upper()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_class_statistics(students)
        elif choice in ("5", "ESC"):
            if save_students(students):
                print("Goodbye!")
                break
            print("The program will remain open so you can try saving again.")
        else:
            print("Invalid menu choice. Please select 1-5 or type ESC.")


if __name__ == "__main__":
    main()
