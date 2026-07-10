from funcion_menu import mostrar_menu_gestion_jugadores


jugadores_tenis = [
    {"id": 1, "nombre": "David Henano Moncada", "pais": "Colombia", "edad": 21, "partidosGanados": [6, 4, 7, 5], "estado": "ACTIVO"},
    {"id": 2, "nombre": "Santiago Pueblo Porras", "pais": "Argentina", "edad": 24, "partidosGanados": [6, 6, 3], "estado": "ACTIVO"},
    {"id": 3, "nombre": "Jhoan Mujica", "pais": "Chile", "edad": 27, "partidosGanados": [7, 6], "estado": "LESIONADO"},
    {"id": 4, "nombre": "Jean Claude Vandame", "pais": "Peru", "edad": 22, "partidosGanados": [6, 2, 6, 6, 4], "estado": "ACTIVO"},
    {"id": 5, "nombre": "Juan Jose Gomez", "pais": "Ecuador", "edad": 20, "partidosGanados": [6], "estado": "ACTIVO"},
    {"id": 6, "nombre": "Alejandro Meneses", "pais": "Mexico", "edad": 25, "partidosGanados": [7, 5, 6, 6], "estado": "LESIONADO"},
    {"id": 7, "nombre": "Alejo Areta", "pais": "Uruguay", "edad": 23, "partidosGanados": [6, 6, 6], "estado": "ACTIVO"},
    {"id": 8, "nombre": "Angie Ausente", "pais": "Paraguay", "edad": 26, "partidosGanados": [6, 4], "estado": "ACTIVO"},
    {"id": 9, "nombre": "Stiven Vampiro", "pais": "Brasil", "edad": 28, "partidosGanados": [7, 6, 6, 5, 6, 4], "estado": "ACTIVO"},
    {"id": 10, "nombre": "JuanJo Profe Gallego", "pais": "Espana", "edad": 29, "partidosGanados": [6, 6, 5, 4, 6], "estado": "LESIONADO"}
]


def crear_jugadores():
    lista_copia = []

    for jugador in jugadores_tenis:
        copia = {
            "id": jugador["id"],
            "nombre": jugador["nombre"],
            "pais": jugador["pais"],
            "edad": jugador["edad"],
            "partidosGanados": jugador["partidosGanados"][:],
            "estado": jugador["estado"]
        }

        lista_copia.append(copia)

    return lista_copia


def mostrar_jugadores(lista_jugadores):

    print("\n=== JUGADORES DE TENIS ===")

    for jugador in lista_jugadores:
        cantidad = len(jugador["partidosGanados"])
        print("------------------------------")
        print(f"ID: {jugador['id']}")
        print(f"Nombre: {jugador['nombre']}")
        print(f"Pais: {jugador['pais']}")
        print(f"Edad: {jugador['edad']}")
        print(f"Estado: {jugador['estado']}")
        print(f"Cantidad de partidos ganados: {cantidad}")
        print(f"Partidos ganados: {jugador['partidosGanados']}")

    print("------------------------------")


def ordenar_jugadores(lista_jugadores):
    lista_jugadores.sort(key=lambda jugador: len(jugador["partidosGanados"]))
    print("Jugadores ordenados de menor a mayor por partidos ganados.")


def insertar_jugador_inicio(lista_jugadores):
    """Inserta un jugador en la primera posicion usando insert()."""
    print("\n=== INSERTAR JUGADOR ===")
    nombre = input("Nombre: ").strip()
    pais = input("Pais: ").strip()
    edad = int(input("Edad: ").strip())
    estado = input("Estado (ACTIVO/LESIONADO): ").strip().upper()

    nuevo_id = 1
    if lista_jugadores:
        nuevo_id = max(jugador["id"] for jugador in lista_jugadores) + 1

    nuevo_jugador = {
        "id": nuevo_id,
        "nombre": nombre,
        "pais": pais,
        "edad": edad,
        "partidosGanados": [],
        "estado": estado
    }

    lista_jugadores.insert(0, nuevo_jugador)
    print("Jugador insertado al inicio correctamente.")


def eliminar_jugador_por_id(lista_jugadores):
    """Elimina un jugador por ID usando remove()."""
    print("\n=== ELIMINAR JUGADOR POR ID ===")
    id_buscar = int(input("Ingresa el ID del jugador a eliminar: ").strip())

    jugador_encontrado = None
    for jugador in lista_jugadores:
        if jugador["id"] == id_buscar:
            jugador_encontrado = jugador
            break

    if jugador_encontrado is None:
        print("No se encontro un jugador con ese ID.")
        return

    lista_jugadores.remove(jugador_encontrado)
    print("Jugador eliminado correctamente.")


def eliminar_ultimo_jugador(lista_jugadores):
    """Elimina el ultimo jugador usando pop()."""
    if not lista_jugadores:
        print("No hay jugadores para eliminar.")
        return

    eliminado = lista_jugadores.pop()
    print(f"Jugador eliminado: {eliminado['nombre']}")


def gestionar_jugadores(lista_jugadores):
    """Gestiona el submenu de jugadores y sus acciones."""
    while True:
        opcion_gestion = mostrar_menu_gestion_jugadores()

        if opcion_gestion == "1":
            mostrar_jugadores(lista_jugadores)
        elif opcion_gestion == "2":
            insertar_jugador_inicio(lista_jugadores)
        elif opcion_gestion == "3":
            eliminar_jugador_por_id(lista_jugadores)
        elif opcion_gestion == "4":
            eliminar_ultimo_jugador(lista_jugadores)
        elif opcion_gestion == "5":
            break
        else:
            print("Opcion invalida. Intenta nuevamente.")
