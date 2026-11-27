
INVALID_LOGIN_CASES = [
    # (id, email, password)
    ("email_inexistente", "no.existe.qa.automation@example.com", "Password123!"),
    ("password_incorrecto", None, "PasswordIncorrecto999!"),  # None => usa el email válido del .env
    ("email_vacio", "", "Password123!"),
    ("password_vacio", None, ""),
    ("email_formato_invalido", "correo-sin-arroba", "Password123!"),
]

ORDER_COUNTRY = "Mexico"
