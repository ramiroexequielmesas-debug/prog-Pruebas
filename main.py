from funciones_paises import *
from tabulate import tabulate

def mostrar_tabla(paises):
    """Muestra una lista de países en formato de tabla."""
    if not paises:
        print("No se encontraron resultados.")
        return

    tabla = [
        [p["nombre"], f"{p['poblacion']:,}", f"{p['superficie']:,}", p["continente"]]
        for p in paises
    ]
    print(tabulate(tabla, headers=["Nombre", "Población", "Superficie (km²)", "Continente"], tablefmt="fancy_grid"))

def mostrar_menu():
    print("\n=== MENÚ DE GESTIÓN DE PAÍSES ===")
    print("1. Buscar país por nombre")
    print("2. Filtrar por continente")
    print("3. Filtrar por rango de población")
    print("4. Filtrar por rango de superficie")
    print("5. Ordenar países")
    print("6. Mostrar estadísticas")
    print("0. Salir")

def main():
    paises = obtener_datos_paises()
    if not paises:
        print("No se pudieron cargar los datos. Saliendo...")
        return

    print("\nContinentes disponibles en la API:", {p['continente'] for p in paises})

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre o parte del nombre del país: ")
            resultados = buscar_pais(paises, nombre)
            mostrar_tabla(resultados)

        elif opcion == "2":
            cont = input("Ingrese el continente: ")
            resultados = filtrar_por_continente(paises, cont)
            mostrar_tabla(resultados)

        elif opcion == "3":
            min_p = int(input("Población mínima: "))
            max_p = int(input("Población máxima: "))
            resultados = filtrar_por_poblacion(paises, min_p, max_p)
            mostrar_tabla(resultados)

        elif opcion == "4":
            min_s = float(input("Superficie mínima: "))
            max_s = float(input("Superficie máxima: "))
            resultados = filtrar_por_superficie(paises, min_s, max_s)
            mostrar_tabla(resultados)

        elif opcion == "5":
            clave = input("Ordenar por (nombre/poblacion/superficie): ").lower()
            desc = input("¿Descendente? (s/n): ").lower() == "s"
            ordenados = ordenar_paises(paises, clave, desc)
            print("\nPrimeros 10 países ordenados:")
            mostrar_tabla(ordenados[:10])

        elif opcion == "6":
            print("\n ESTADÍSTICAS:")
            print("País con mayor población:", pais_mayor_poblacion(paises)["nombre"])
            print("País con menor población:", pais_menor_poblacion(paises)["nombre"])
            print("Promedio de población:", round(promedio_poblacion(paises), 2))
            print("Promedio de superficie:", round(promedio_superficie(paises), 2))
            print("Cantidad de países por continente:")
            for cont, cant in cantidad_por_continente(paises).items():
                print(f"  - {cont}: {cant}")

        elif opcion == "0":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
