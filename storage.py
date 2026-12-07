from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "StudentPerformanceFactors.csv"

COLUMNS = [
    "Hours_Studied",
    "Attendance",
    "Parental_Involvement",
    "Access_to_Resources",
    "Extracurricular_Activities",
    "Sleep_Hours",
    "Previous_Scores",
    "Motivation_Level",
    "Internet_Access",
    "Tutoring_Sessions",
    "Family_Income",
    "Teacher_Quality",
    "School_Type",
    "Peer_Influence",
    "Physical_Activity",
    "Learning_Disabilities",
    "Parental_Education_Level",
    "Distance_from_Home",
    "Gender",
    "Exam_Score"
]


def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            "Dataset not found. Put StudentPerformanceFactors.csv "
            "inside the data folder."
        )

    return pd.read_csv(DATA_FILE)


def add_student_record():
    print("\n--- Add New Student Record ---")
    print("Enter the details carefully.")

    try:
        record = {}

        record["Hours_Studied"] = float(input("Hours Studied: "))
        record["Attendance"] = float(input("Attendance (0-100): "))

        record["Parental_Involvement"] = input(
            "Parental Involvement: "
        )
        record["Access_to_Resources"] = input(
            "Access to Resources: "
        )
        record["Extracurricular_Activities"] = input(
            "Extracurricular Activities: "
        )

        record["Sleep_Hours"] = float(input("Sleep Hours: "))
        record["Previous_Scores"] = float(input("Previous Scores: "))

        record["Motivation_Level"] = input("Motivation Level: ")
        record["Internet_Access"] = input("Internet Access: ")

        record["Tutoring_Sessions"] = int(
            input("Tutoring Sessions: ")
        )

        record["Family_Income"] = input("Family Income: ")
        record["Teacher_Quality"] = input("Teacher Quality: ")
        record["School_Type"] = input("School Type: ")
        record["Peer_Influence"] = input("Peer Influence: ")

        record["Physical_Activity"] = float(
            input("Physical Activity: ")
        )

        record["Learning_Disabilities"] = input(
            "Learning Disabilities: "
        )
        record["Parental_Education_Level"] = input(
            "Parental Education Level: "
        )
        record["Distance_from_Home"] = input(
            "Distance from Home: "
        )
        record["Gender"] = input("Gender: ")

        record["Exam_Score"] = float(input("Exam Score (0-100): "))

        if not 0 <= record["Attendance"] <= 100:
            raise ValueError("Attendance must be between 0 and 100.")

        if not 0 <= record["Exam_Score"] <= 100:
            raise ValueError("Exam score must be between 0 and 100.")

        if any(record[column] == "" for column in COLUMNS):
            raise ValueError("Fields cannot be left empty.")

        new_record = pd.DataFrame([record], columns=COLUMNS)

        existing_data = load_data()
        updated_data = pd.concat(
            [existing_data, new_record],
            ignore_index=True
        )

        updated_data.to_csv(DATA_FILE, index=False)

        print("\nStudent record added successfully!")

    except ValueError as error:
        print("Invalid input:", error)

    except FileNotFoundError as error:
        print(error)

    except Exception as error:
        print("Something went wrong:", error)