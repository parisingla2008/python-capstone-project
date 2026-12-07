from models import PerformanceStudent, InvalidMarksError
from storage import load_data, add_student_record
from analysis import perform_analysis


def display_menu():
    print("\n" + "=" * 50)
    print(" STUDENT GRADE & PERFORMANCE ANALYTICS SYSTEM")
    print("=" * 50)

    print("1. View Dataset")
    print("2. Add New Student Record")
    print("3. View Student Grade")
    print("4. Perform Data Analysis")
    print("5. Exit")

    print("=" * 50)


def view_dataset():
    try:
        df = load_data()

        print("\n========== STUDENT DATASET ==========")
        print(df.head(10))

        print("\nTotal Records:", len(df))
        print("Total Columns:", len(df.columns))

    except Exception as error:
        print("Error:", error)


def view_student_grade():
    print("\n========== STUDENT GRADE CALCULATOR ==========")

    try:
        name = input("Enter Student Name: ")

        exam_score = float(input("Enter Exam Score (0-100): "))
        attendance = float(input("Enter Attendance (0-100): "))

        if not 0 <= attendance <= 100:
            raise ValueError("Attendance must be between 0 and 100.")

        student = PerformanceStudent(
            name,
            exam_score,
            attendance
        )

        print("\n" + student.display_result())

    except InvalidMarksError as error:
        print("Invalid Exam Score:", error)

    except ValueError as error:
        print("Invalid Input:", error)


def main():
    print("\nWelcome to Student Performance Analytics!")

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            view_dataset()

        elif choice == "2":
            add_student_record()

        elif choice == "3":
            view_student_grade()

        elif choice == "4":
            try:
                perform_analysis()
            except Exception as error:
                print("Analysis Error:", error)

        elif choice == "5":
            print("\nThank you for using the project!")
            print("Program Ended.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()