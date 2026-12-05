import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton

app = QApplication(sys.argv)
window = QWidget()
window.setWindowTitle("My First Python Application")
window.resize(1000,800)
button = QPushButton("Click Me!", window)
button.clicked.connect(lambda:
button.setText("Hellow World!"))
window.show()
sys.exit(app.exec())
