from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from storage import load_data


BASE_DIR = Path(__file__).resolve().parent
GRAPH_DIR = BASE_DIR / "graphs"


def load_and_clean_data():
    df = load_data()

    print("\nOriginal Dataset Shape:", df.shape)

    # Remove duplicate records
    df = df.drop_duplicates()

    # Separate numerical and categorical columns
    numerical_columns = df.select_dtypes(
        include=np.number
    ).columns

    categorical_columns = df.select_dtypes(
        exclude=np.number
    ).columns

    # Fill missing numerical values with median
    for column in numerical_columns:
        df[column] = df[column].fillna(df[column].median())

    # Fill missing categorical values with mode
    for column in categorical_columns:
        if df[column].isnull().any():
            mode_value = df[column].mode()

            if not mode_value.empty:
                df[column] = df[column].fillna(mode_value[0])

    print("Cleaned Dataset Shape:", df.shape)
    print("Missing Values After Cleaning:", df.isnull().sum().sum())

    return df


def recursive_average(numbers):
    if len(numbers) == 0:
        return 0

    if len(numbers) == 1:
        return numbers[0]

    return (
        numbers[0]
        + (len(numbers) - 1) * recursive_average(numbers[1:])
    ) / len(numbers)


def show_basic_statistics(df):
    print("\n========== BASIC STATISTICS ==========")

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nData Types:")
    print(df.dtypes)

    print("\nNumerical Summary:")
    print(df.describe())

    print("\nAverage Exam Score:")
    print(round(df["Exam_Score"].mean(), 2))

    print("\nMedian Exam Score:")
    print(round(df["Exam_Score"].median(), 2))

    print("\nStandard Deviation:")
    print(round(df["Exam_Score"].std(), 2))

    print("\nAverage Attendance:")
    print(round(df["Attendance"].mean(), 2))

    print("\nAverage Study Hours:")
    print(round(df["Hours_Studied"].mean(), 2))

    # Recursion demonstration using the first 100 exam scores
    scores = df["Exam_Score"].head(100).tolist()

    print("\nRecursive Average of First 100 Exam Scores:")
    print(round(recursive_average(scores), 2))


def analyse_categories(df):
    print("\n========== CATEGORY ANALYSIS ==========")

    print("\nAverage Exam Score by Motivation Level:")
    print(
        df.groupby("Motivation_Level")["Exam_Score"]
        .mean()
        .round(2)
    )

    print("\nAverage Exam Score by School Type:")
    print(
        df.groupby("School_Type")["Exam_Score"]
        .mean()
        .round(2)
    )

    print("\nAverage Exam Score by Parental Involvement:")
    print(
        df.groupby("Parental_Involvement")["Exam_Score"]
        .mean()
        .round(2)
    )


def calculate_grades(df):
    def grade(score):
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        elif score >= 50:
            return "E"
        else:
            return "F"

    df = df.copy()

    # List comprehension demonstration
    df["Grade"] = [grade(score) for score in df["Exam_Score"]]

    print("\n========== GRADE DISTRIBUTION ==========")
    print(df["Grade"].value_counts().sort_index())

    return df


def identify_students_needing_support(df):
    print("\n========== ACADEMIC SUPPORT ANALYSIS ==========")

    support_students = df[
        (df["Attendance"] < 75) |
        (df["Exam_Score"] < 40)
    ]

    print(
        "\nNumber of records flagged for academic support:",
        len(support_students)
    )

    print("\nFirst 10 flagged records:")
    print(
        support_students[
            ["Attendance", "Hours_Studied", "Exam_Score"]
        ].head(10)
    )

    print(
        "\nNote: The attendance and score thresholds are simple "
        "project rules, not official academic criteria."
    )

    return support_students


def show_top_students(df):
    print("\n========== TOP PERFORMING RECORDS ==========")

    top_students = df.sort_values(
        by="Exam_Score",
        ascending=False
    ).head(10)

    print(
        top_students[
            ["Hours_Studied", "Attendance", "Exam_Score"]
        ]
    )

    # Lambda function demonstration
    scores = list(
        map(lambda value: round(value, 2),
            top_students["Exam_Score"])
    )

    print("\nTop 10 Exam Scores:", scores)


def create_graphs(df):
    GRAPH_DIR.mkdir(exist_ok=True)

    # Graph 1: Exam Score Distribution
    plt.figure(figsize=(8, 5))
    plt.hist(
        df["Exam_Score"],
        bins=20,
        edgecolor="black"
    )
    plt.title("Distribution of Exam Scores")
    plt.xlabel("Exam Score")
    plt.ylabel("Number of Students")
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / "exam_score_distribution.png")
    plt.close()

    # Graph 2: Attendance vs Exam Score
    plt.figure(figsize=(8, 5))
    plt.scatter(
        df["Attendance"],
        df["Exam_Score"],
        alpha=0.5
    )
    plt.title("Attendance vs Exam Score")
    plt.xlabel("Attendance (%)")
    plt.ylabel("Exam Score")
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / "attendance_vs_exam_score.png")
    plt.close()

    # Graph 3: Study Hours vs Exam Score
    plt.figure(figsize=(8, 5))
    plt.scatter(
        df["Hours_Studied"],
        df["Exam_Score"],
        alpha=0.5
    )
    plt.title("Study Hours vs Exam Score")
    plt.xlabel("Hours Studied")
    plt.ylabel("Exam Score")
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / "study_hours_vs_exam_score.png")
    plt.close()

    # Graph 4: Motivation Level vs Exam Score
    motivation_scores = df.groupby(
        "Motivation_Level"
    )["Exam_Score"].mean()

    plt.figure(figsize=(8, 5))
    motivation_scores.plot(kind="bar", edgecolor="black")
    plt.title("Average Exam Score by Motivation Level")
    plt.xlabel("Motivation Level")
    plt.ylabel("Average Exam Score")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / "motivation_vs_exam_score.png")
    plt.close()

    # Graph 5: School Type vs Exam Score
    school_scores = df.groupby(
        "School_Type"
    )["Exam_Score"].mean()

    plt.figure(figsize=(8, 5))
    school_scores.plot(kind="bar", edgecolor="black")
    plt.title("Average Exam Score by School Type")
    plt.xlabel("School Type")
    plt.ylabel("Average Exam Score")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(GRAPH_DIR / "school_type_vs_exam_score.png")
    plt.close()

    print("\nAll five graphs have been saved in the graphs folder.")


def save_insights(df, support_students):
    insights_file = BASE_DIR / "insights.txt"

    with open(insights_file, "w", encoding="utf-8") as file:
        file.write("STUDENT PERFORMANCE ANALYSIS REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Total Records: {len(df)}\n")
        file.write(
            f"Average Exam Score: {df['Exam_Score'].mean():.2f}\n"
        )
        file.write(
            f"Average Attendance: {df['Attendance'].mean():.2f}%\n"
        )
        file.write(
            f"Average Study Hours: {df['Hours_Studied'].mean():.2f}\n"
        )

        file.write(
            f"\nRecords Flagged for Academic Support: "
            f"{len(support_students)}\n"
        )

        file.write("\nGrade Distribution:\n")
        file.write(
            df["Grade"].value_counts().sort_index().to_string()
        )

        file.write("\n\nAverage Score by Motivation Level:\n")
        file.write(
            df.groupby("Motivation_Level")["Exam_Score"]
            .mean()
            .round(2)
            .to_string()
        )

    print("\nAnalysis report saved as insights.txt")


def perform_analysis():
    df = load_and_clean_data()

    show_basic_statistics(df)
    analyse_categories(df)

    df = calculate_grades(df)

    support_students = identify_students_needing_support(df)

    show_top_students(df)

    create_graphs(df)

    save_insights(df, support_students)

    print("\nAnalysis completed successfully!")