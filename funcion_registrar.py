def registrar_usuario(usuarios):
    print("=== REGISTRO ===")
    correo = input("Ingresa tu correo: ").strip()
    password = input("Ingresa tu password: ").strip()

    nuevo_usuario = {
        "correo": correo,
        "password": password
    }

    usuarios.append(nuevo_usuario)
    print("Usuario registrado correctamente.\n")


def validar_credenciales(usuarios):
    print("=== LOGIN ===")
    intentos_maximos = 3

    for numero_intentos in range(1, intentos_maximos + 1):
        correo = input("Correo: ").strip()
        password = input("Password: ").strip()

        for usuario in usuarios:
            if usuario["correo"] == correo and usuario["password"] == password:
                print("Login exitoso")
                return True

        intentos_restantes = intentos_maximos - numero_intentos
        if intentos_restantes > 0:
            print(f"Credenciales incorrectas. Intentos restantes: {intentos_restantes}")

    print("Cuenta bloqueada temporalmente")
    return False


def login(usuarios):
    return validar_credenciales(usuarios)
