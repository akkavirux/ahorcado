from juego import jugar

### VARIABLES GLOBALES
partidas = 0
victorias = 0
derrotas = 0


### DEFINIMOS MENÚ CON TRES OPCIONES: JUGAR, ESTADÍSTICAS O SALIR.
def menu():
    global victorias, derrotas, partidas


    print("   AHORCADO    ")
    print("  Versión 1.3  ")
    print("_______________")
    print("")
    print("1. Nueva partida")
    print("2. Mostrar estadísticas")
    print("3. Salir")

    while True:
        opcion = int(input("Selecciona una opción: "))   # selección de opción
        if opcion > 3:
            print("Introduce '1', '2' o '3'.")
            continue
        elif opcion < 1:
            print("Introduce '1', '2' o '3'.")
            continue
        elif opcion == 3:   # salir 
            break
        elif opcion == 2:   # mostramos estadísticas
            mostrar_estadisticas()
        elif opcion == 1:   # jugar: desplegamos menú de dificultad
            print("Modos de juego:")
            print("1. Fácil")
            print("2. Normal")
            print("3. Difícil")
            eleccion = int(input("Selecciona la dificultad: "))   # selección de opción

            if eleccion > 3:
                print("Selecciona 1, 2 o 3.")
                continue
            elif eleccion < 1:
                print("Selecciona 1, 2 o 3.")
                continue
            elif eleccion == 1:
                intentos = 8
                print("Has seleccionado: FACIL")
                print("Tienes", intentos, " intentos.")
            elif eleccion == 2:
                intentos = 6
                print("Has seleccionado: NORMAL")
                print("Tienes", intentos, " intentos.")
            elif eleccion == 3:
                intentos = 4
                print("Has seleccionado: DIFICIL")
                print("Tienes", intentos, " intentos.")
            else:
                print("Selecciona 1, 2 o 3")
                continue

            print("Comienza la partida!")
            resultado = jugar(intentos)   # llamamos a nuestra función jugar() pasándole la dificultad elegida, y guardamos el valor que nos devuelve (victoria/derrota) en resultado


            if resultado != "abandono":
                partidas = partidas + 1
                if resultado == "victoria":
                    victorias = victorias + 1
                elif resultado == "derrota":
                    derrotas = derrotas + 1
            else:
                continue


        else:
            print("Introduce '1', '2' o '3'.")
            continue


def mostrar_estadisticas():
    print("====== ESTADISTICAS ======")
    print("")
    print("Partidas jugadas: ",partidas)
    print("Victorias: ", victorias)
    print("Derrotas: ", derrotas)
    print("")
    print("==========================")

    if partidas == 0:
        print("Porcentaje de victorias: Juega al menos una partida.")
    else:
        porcentaje = (victorias / partidas) * 100
        print("Porcentaje de victorias: ", porcentaje)