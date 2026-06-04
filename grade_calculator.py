import importlib
import sys

qt_module = None
for module_name in ("PyQt6.QtWidgets", "PyQt5.QtWidgets", "PySide6.QtWidgets", "PySide2.QtWidgets"):
    try:
        qt_module = importlib.import_module(module_name)
        break
    except ImportError:
        continue

if qt_module is None:
    raise ImportError("No Qt binding found. Install PyQt6, PyQt5, PySide6, or PySide2.")

QApplication = qt_module.QApplication
QWidget = qt_module.QWidget
QLabel = qt_module.QLabel
QLineEdit = qt_module.QLineEdit
QPushButton = qt_module.QPushButton
QVBoxLayout = qt_module.QVBoxLayout
QMessageBox = qt_module.QMessageBox

class GradeCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Student Grade Calculator')

        # Create widgets
        self.name_label = QLabel('Student Name:')
        self.name_input = QLineEdit()

        self.quiz_label = QLabel('Quiz Grade:')
        self.quiz_input = QLineEdit()

        self.activity_label = QLabel('Activity Grade:')
        self.activity_input = QLineEdit()

        self.exam_label = QLabel('Exam Grade:')
        self.exam_input = QLineEdit()

        self.calculate_button = QPushButton('Calculate Average')
        self.calculate_button.clicked.connect(self.calculate_average)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.quiz_label)
        layout.addWidget(self.quiz_input)
        layout.addWidget(self.activity_label)
        layout.addWidget(self.activity_input)
        layout.addWidget(self.exam_label)
        layout.addWidget(self.exam_input)
        layout.addWidget(self.calculate_button)

        self.setLayout(layout)

    def calculate_average(self):
        try:
            name = self.name_input.text()
            quiz_grade = float(self.quiz_input.text())
            activity_grade = float(self.activity_input.text())
            exam_grade = float(self.exam_input.text())

            average = (quiz_grade + activity_grade + exam_grade) / 3
            remarks = 'Passed' if average >= 75 else 'Failed'

            QMessageBox.information(self, 'Result', f'Student Name: {name}\nAverage Grade: {average:.2f}\nRemarks: {remarks}')
        
        except ValueError:
            QMessageBox.warning(self, 'Input Error', 'Please enter valid numeric grades.')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    calculator = GradeCalculator()
    calculator.show()
    sys.exit(app.exec())