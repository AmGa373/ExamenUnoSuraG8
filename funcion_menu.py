"""Funciones del menu principal."""


def mostrar_menu():
    """Muestra el menu principal y retorna la opcion seleccionada."""
    print("\n========================")
    print("Academia de Tennis SuraG8")
    print("========================")
    print("1. Mostrar jugadores")
    print("2. Gestionar jugadores")
    print("3. Ordenar jugadores por cantidad de partidos ganados")
    print("4. Salir")

    opcion = input("Selecciona una opcion: ").strip()
    return opcion


def mostrar_menu_gestion_jugadores():
    print("\n--- GESTIONAR JUGADORES ---")
    print("1. Mostrar jugadores")
    print("2. Insertar jugador al inicio")
    print("3. Eliminar jugador por ID")
    print("4. Eliminar ultimo jugador")
    print("5. Volver")

    opcion = input("Selecciona una opcion: ").strip()
    return opcion
