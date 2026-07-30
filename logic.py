import csv
from PyQt6.QtWidgets import QMessageBox
from student import Student


class GradeProgram:

    def __init__(self, ui):
        self.ui = ui

        self.ui.submitButton.clicked.connect(self.submit)

    def submit(self):

        try:

            name = self.ui.nameLineEdit.text().strip()

            if name == "":
                QMessageBox.warning(None, "Error", "Enter a student name.")
                return

            attempts = int(self.ui.attemptsLineEdit.text())

            if attempts <= 0:
                QMessageBox.warning(None, "Error", "Attempts must be greater than 0.")
                return

            scores = []

            score1 = int(self.ui.score1LineEdit.text())

            if score1 < 0 or score1 > 100:
                QMessageBox.warning(None, "Error", "Score 1 must be between 0 and 100.")
                return

            scores.append(score1)

            if attempts >= 2:

                score2 = int(self.ui.score2LineEdit.text())

                if score2 < 0 or score2 > 100:
                    QMessageBox.warning(None, "Error", "Score 2 must be between 0 and 100.")
                    return

                scores.append(score2)

            student = Student(name, scores)

            grades = student.get_grades()

            with open("grades.csv", "w", newline="") as file:

                writer = csv.writer(file)

                writer.writerow(["Student", "Score", "Grade"])

                for i in range(len(scores)):
                    writer.writerow([name, scores[i], grades[i]])

            message = ""

            message += "Student: " + name + "\n\n"

            best = student.get_best_score()

            message += "Best Score: " + str(best) + "\n\n"

            for i in range(len(scores)):
                message += "Score "
                message += str(i + 1)
                message += ": "
                message += str(scores[i])
                message += "   Grade: "
                message += grades[i]
                message += "\n"

            QMessageBox.information(None, "Grades", message)

            self.ui.statusLabel.setText("Submitted")
            self.ui.statusLabel.show()

        except ValueError:

            QMessageBox.warning(None,
                                "Error",
                                "Only whole numbers are allowed.")