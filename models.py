class InvalidMarksError(Exception):
    """Custom exception for invalid exam scores."""
    pass


class Student:
    def __init__(self, name, exam_score, attendance):
        self.name = name
        self.exam_score = exam_score
        self.attendance = attendance

    @property
    def exam_score(self):
        return self._exam_score

    @exam_score.setter
    def exam_score(self, value):
        if not 0 <= value <= 100:
            raise InvalidMarksError("Exam score must be between 0 and 100.")
        self._exam_score = value

    def calculate_grade(self):
        if self.exam_score >= 90:
            return "A"
        elif self.exam_score >= 80:
            return "B"
        elif self.exam_score >= 70:
            return "C"
        elif self.exam_score >= 60:
            return "D"
        elif self.exam_score >= 50:
            return "E"
        else:
            return "F"

    def display_result(self):
        return (
            f"Name: {self.name}\n"
            f"Exam Score: {self.exam_score}\n"
            f"Attendance: {self.attendance}%\n"
            f"Grade: {self.calculate_grade()}"
        )


class PerformanceStudent(Student):
    """Child class demonstrating inheritance and method overriding."""

    def display_result(self):
        result = super().display_result()

        if self.exam_score >= 90 and self.attendance >= 75:
            status = "Excellent Performance"
        elif self.exam_score < 40 or self.attendance < 75:
            status = "Needs Academic Support"
        else:
            status = "Satisfactory Performance"

        return result + f"\nPerformance Status: {status}"

