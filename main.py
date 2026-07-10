from funcion_registrar import registrar_usuario, login
from funcion_jugadores import (
    crear_jugadores,
    mostrar_jugadores,
    ordenar_jugadores,
    gestionar_jugadores,
)
from funcion_menu import mostrar_menu

usuarios_registrados = []

print("Bienvenido a Academia de Tennis SuraG8, para iniciar registrate")

registrar_usuario(usuarios_registrados)

acceso = login(usuarios_registrados)
if acceso:
    lista_jugadores = crear_jugadores()

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            mostrar_jugadores(lista_jugadores)
        elif opcion == "2":
            gestionar_jugadores(lista_jugadores)
        elif opcion == "3":
            ordenar_jugadores(lista_jugadores)
            mostrar_jugadores(lista_jugadores)
        elif opcion == "4":
            print("Saliendo del programa...")
            break
        else:
            print("Opcion invalida. Intenta nuevamente.")

