SUBJECTS = ["English", "Mathematics", "Science", "Computer", "History"]

PASS_MARKS = 35
MAX_MARKS = 100


def get_grade(percentage, passed):
    if not passed:
        return "F"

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
        return "E"


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks: "))

            if not 0 <= marks <= MAX_MARKS:
                raise ValueError("Marks must be between 0 and 100")

            return marks

        except ValueError as error:
            print(f"❌ {error}")


def calculate_result(marks):
    total = sum(marks.values())
    maximum = len(marks) * MAX_MARKS
    percentage = (total / maximum) * 100

    passed = all(mark >= PASS_MARKS for mark in marks.values())

    highest = max(marks, key=marks.get)
    lowest = min(marks, key=marks.get)

    return {
        "total": total,
        "maximum": maximum,
        "percentage": percentage,
        "grade": get_grade(percentage, passed),
        "status": "PASS" if passed else "FAIL",
        "highest": highest,
        "lowest": lowest,
    }


def main():
    print("Student Grade System")
    print("---------------------------")

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = {}

    for subject in SUBJECTS:
        marks[subject] = get_marks(subject)

    result = calculate_result(marks)

    print("\n======== REPORT CARD ========")
    print(f"Name: {name}")
    print(f"Roll: {roll}")

    for subject, mark in marks.items():
        print(f"{subject}: {mark:g}/100")

    print("---------------------------")

    print(f"Total: {result['total']:g}/{result['maximum']}")
    print(f"Percentage: {result['percentage']:.2f}%")
    print(f"Grade: {result['grade']}")
    print(f"Status: {result['status']}")
    print(f"Highest: {result['highest']}")
    print(f"Lowest: {result['lowest']}")


if __name__ == "__main__":
    main()
