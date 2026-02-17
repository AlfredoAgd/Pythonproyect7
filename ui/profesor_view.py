# ui/profesor_view.py
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton

# ui/profesor_view.py
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QVBoxLayout


class ProfesorView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Portal Profesor")

        self.lbl_welcome = QLabel("Bienvenido Profesor")
        self.lbl_welcome.setAlignment(Qt.AlignCenter)
        self.lbl_welcome.setStyleSheet("font-size: 18px; font-weight: bold;")

        self.btn_logout = QPushButton("Cerrar Sesión")

        layout = QVBoxLayout(self)
        layout.addStretch(1)
        layout.addWidget(self.lbl_welcome)
        layout.addSpacing(20)
        layout.addWidget(self.btn_logout)
        layout.addStretch(1)

    def set_welcome(self, username: str):
        self.lbl_welcome.setText(f"Bienvenido, {username}")