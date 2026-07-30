import sys
from PyQt6.QtWidgets import QApplication, QMainWindow

from gui import Ui_MainWindow
from logic import GradeProgram


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.statusLabel.hide()

        self.program = GradeProgram(self.ui)


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()