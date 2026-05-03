import sys

from PyQt6.QtWidgets import QApplication

from frontend.login import LoginWindow

app = QApplication([])
window = LoginWindow()
window.show()
sys.exit(app.exec())
