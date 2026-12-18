
import csv
from pathlib import Path


# 1. Read CSV file
def load_csv(filename):
    students = []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["attendance"] = float(row["attendance"])
            row["study_hours"] = float(row["study_hours"])
            row["marks"] = float(row["marks"])
            students.append(row)

    return students


# 2. Analyze student data using OOP
class StudentAnalyzer:

    def __init__(self, students):
        self.students = students

    def calculate_summary(self):

        marks = [s["marks"] for s in self.students]

        total_students = len(self.students)
        average_marks = sum(marks) / total_students

        highest = max(marks)
        lowest = min(marks)

        passed = [s for s in self.students if s["marks"] >= 40]
        failed = [s for s in self.students if s["marks"] < 40]

        average_attendance = sum(
            s["attendance"] for s in self.students
        ) / total_students

        average_study_hours = sum(
            s["study_hours"] for s in self.students
        ) / total_students

        # Lambda function
        top_student = max(
            self.students,
            key=lambda s: s["marks"]
        )

        return {
            "Total Students": total_students,
            "Average Marks": round(average_marks, 2),
            "Highest Marks": highest,
            "Lowest Marks": lowest,
            "Passed Students": len(passed),
            "Failed Students": len(failed),
            "Average Attendance": round(average_attendance, 2),
            "Average Study Hours": round(average_study_hours, 2),
            "Top Student": top_student["name"]
        }


# 3. Main function
def main():

    filename = Path(__file__).with_name("student_data.csv")

    try:
        students = load_csv(filename)

        if not students:
            print("CSV file is empty.")
            return

        analyzer = StudentAnalyzer(students)
        summary = analyzer.calculate_summary()

        print("\nSTUDENT PERFORMANCE SUMMARY")
        print("----------------------------")

        for key, value in summary.items():
            print(f"{key}: {value}")

    except FileNotFoundError:
        print("CSV file not found.")

    except (ValueError, ZeroDivisionError):
        print("Invalid or empty student data.")


if __name__ == "__main__":
    main()
