# presenters/alumno_presenter.py
from ui.alumno_view import AlumnoView


class AlumnoPresenter:
    def __init__(self, view: AlumnoView, on_logout):
        self.view = view
        self.on_logout = on_logout
        self.view.btn_salir.clicked.connect(self._handle_logout)

    def show(self, username: str):
        self.view.set_welcome(username)
        self.view.show()

    def _handle_logout(self):
        self.view.close()
        self.on_logout()