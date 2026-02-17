# core/app_shell.py
from PyQt5.QtWidgets import QStackedWidget
from ui.login_view import LoginView
from ui.main_view import MainView
from ui.alumno_view import AlumnoView
from ui.profesor_view import ProfesorView
from services.auth_service import AuthService
from presenters.login_presenter import LoginPresenter


class AppShell(QStackedWidget):
    PAGE_LOGIN = 0
    PAGE_ADMIN = 1
    PAGE_ALUMNO = 2
    PAGE_PROFESOR = 3

    def __init__(self):
        super().__init__()

        # Crear todas las vistas
        self.login_view = LoginView()
        self.admin_view = MainView()
        self.alumno_view = AlumnoView()
        self.profesor_view = ProfesorView()

        # Servicio de autenticación
        self.auth_service = AuthService()

        # Presenter del login
        self.login_presenter = LoginPresenter(
            view=self.login_view,
            auth=self.auth_service,
            on_success=self._handle_login_success
        )

        # Agregar vistas al stack
        self.addWidget(self.login_view)
        self.addWidget(self.admin_view)
        self.addWidget(self.alumno_view)
        self.addWidget(self.profesor_view)

        # Conectar botones de logout
        self.admin_view.btn_logout.clicked.connect(self._logout)
        self.alumno_view.btn_logout.clicked.connect(self._logout)
        self.profesor_view.btn_logout.clicked.connect(self._logout)

        # Mostrar login al inicio
        self.setCurrentIndex(self.PAGE_LOGIN)
        self.setWindowTitle("Sistema Escolar - MVP")
        self.resize(640, 400)

    def _handle_login_success(self, username: str, user_type: str):
        """Cambia a la vista según el tipo de usuario"""
        if user_type == "admin":
            self.admin_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_ADMIN)
        elif user_type == "alumno":
            self.alumno_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_ALUMNO)
        elif user_type == "profesor":
            self.profesor_view.set_welcome(username)
            self.setCurrentIndex(self.PAGE_PROFESOR)

    def _logout(self):
        """Vuelve a la pantalla de login"""
        self.setCurrentIndex(self.PAGE_LOGIN)
        self.login_view.txt_usuario.clear()
        self.login_view.txt_password.clear()
        self.login_view.lbl_titulo.setText("Iniciar sesión")
        self.login_view.lbl_titulo.setStyleSheet("font-size: 18px; font-weight: bold;")