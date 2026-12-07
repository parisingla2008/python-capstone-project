# Student Grade & Performance Analytics System

A Python-based application designed to manage student performance records, calculate grades, and analyse academic data using data-processing and visualisation libraries.

## 📌 Project Overview

The **Student Grade & Performance Analytics System** is a menu-driven Python application that helps organise student performance data and generate useful academic insights.

It allows users to view the dataset, add new student records, calculate individual grades, and perform data analysis through statistical summaries and graphical visualisations.

## 🎯 Objectives

- Organise and manage student performance records.
- Calculate grades based on examination scores.
- Identify students who may need academic support.
- Analyse the relationship between attendance, study hours, and examination scores.
- Present academic data through graphs and statistical summaries.

## ✨ Features

- **Menu-Driven Interface:** Simple options to access the application's functions.
- **Dataset Management:** View existing records and add new student records.
- **Grade Calculation:** Assign grades based on examination scores.
- **Input Validation:** Validate examination scores and attendance values.
- **Object-Oriented Programming:** Use classes, inheritance, encapsulation, and method overriding.
- **Data Cleaning:** Handle missing values and remove duplicate records.
- **Statistical Analysis:** Calculate mean, median, standard deviation, and other summaries.
- **Academic Support Analysis:** Identify records with attendance below 75% or examination scores below 40.
- **Data Visualisation:** Generate five graphs to explore student performance.
- **Insights Report:** Save a summary of the analysis in `insights.txt`.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data handling and analysis |
| NumPy | Numerical calculations |
| Matplotlib | Data visualisation |
| CSV | Student data storage |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Student-Grade-Performance-Analytics/
│
├── main.py
├── models.py
├── storage.py
├── analysis.py
├── insights.txt
│
├── data/
│   └── StudentPerformanceFactors.csv
│
└── graphs/
    ├── exam_score_distribution.png
    ├── attendance_vs_exam_score.png
    ├── study_hours_vs_exam_score.png
    ├── motivation_vs_exam_score.png
    └── school_type_vs_exam_score.png
```

*The dataset and graph filenames should match the files in your actual project folder.*

## 📄 Module Description

| File | Description |
|---|---|
| `main.py` | Displays the menu and controls the main application. |
| `models.py` | Defines student classes, grade calculation, and custom exception handling. |
| `storage.py` | Loads student data and adds new records to the CSV file. |
| `analysis.py` | Performs data cleaning, statistical analysis, and graph generation. |
| `insights.txt` | Stores the generated academic analysis summary. |

## 📊 Data Analysis & Visualisation

The project generates the following five visualisations:

1. Exam Score Distribution
2. Attendance vs Exam Score
3. Study Hours vs Exam Score
4. Average Exam Score by Motivation Level
5. Average Exam Score by School Type

The analysis also includes grade distribution, category-wise averages, top-performing records, and records flagged for academic support.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Student-Grade-Performance-Analytics
```

### 3. Install Required Libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Add the Dataset

Place `StudentPerformanceFactors.csv` inside the `data` folder.

### 5. Run the Application

```bash
python main.py
```

## ▶️ Application Menu

The application provides these options:

```text
1. View Dataset
2. Add New Student Record
3. View Student Grade
4. Perform Data Analysis
5. Exit
```

Select an option from the menu to use the corresponding feature.

## 📈 Project Outcome

This project demonstrates the practical use of Python programming, object-oriented concepts, CSV file handling, data processing, statistical calculations, and graphical visualisation.

It provides an organised way to explore academic performance data and identify patterns that may help in understanding student performance.

## 👩‍💻 Author

**Pari Singla**  
Btech CSE (AL&ML)
K.R. Mangalam University

- **GitHub:** 
https://github.com/parisingla2008/python-capstone-project
---

*Developed as a Python programming capstone mini-project.*
