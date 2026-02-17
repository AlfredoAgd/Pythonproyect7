# presenters/profesor_presenter.py
from ui.profesor_view import ProfesorView


class ProfesorPresenter:
    def __init__(self, view: ProfesorView, on_logout):
        self.view = view
        self.on_logout = on_logout
        self.view.btn_salir.clicked.connect(self._handle_logout)

    def show(self, username: str):
        self.view.set_welcome(username)
        self.view.show()

    def _handle_logout(self):
        self.view.close()
        self.on_logout()