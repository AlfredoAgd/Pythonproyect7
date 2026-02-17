# services/auth_service.py

class AuthResult:
    """Resultado de un intento de autenticación"""

    def __init__(self, ok: bool, user_type: str = "", message: str = ""):
        self.ok = ok
        self.user_type = user_type
        self.message = message


class AuthService:
    """
    Servicio de autenticación con 3 usuarios.
    """

    def __init__(self):
        # Diccionario simple: {usuario: (contraseña, tipo)}
        self._users = {
            "admin": ("1234", "admin"),
            "alumno": ("1234", "alumno"),
            "profesor": ("1234", "profesor")
        }

    def login(self, username: str, password: str) -> AuthResult:
        if not username or not password:
            return AuthResult(False, "", "Usuario y contraseña son requeridos.")

        username_lower = username.lower()
        if username_lower in self._users:
            stored_password, user_type = self._users[username_lower]
            if password == stored_password:
                return AuthResult(True, user_type, "Autenticación exitosa.")

        return AuthResult(False, "", "Usuario o contraseña incorrectos.")