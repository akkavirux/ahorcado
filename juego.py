from palabras import elegir_palabra
from dibujos import dibujos


def mostrar_palabra(palabra, letras_dichas):
    resultado = ""
    for p in palabra:
        if p in letras_dichas:
            resultado = resultado + p + " "
        else:
            resultado = resultado + "_ "
    return resultado



def jugar(intentos):

    palabra = elegir_palabra()                                                   # llamamos a nuestra función que nos elige una palabra al azar
    letras_dichas = []

    fallos = 0

    print(dibujos[fallos])

    # print(palabra)          # PARA COMPROBACIÓN

    while fallos < intentos:

        ### SE LE PIDE UNA LETRA y SE COMPRUEBA EL INPUT
        letra_jugador = input("Mete una letra (0 para abandonar):").lower()

        ### COMPROBAMOS SI QUIERE ABANDONAR
        if letra_jugador == "0":
            print("Has abandonado.")
            return "abandono"

        if len(letra_jugador) > 1:
            print("Solo puedes meter una letra.")
            continue
        elif len(letra_jugador) == 0:
            print("Debes meter una letra.")
            continue
        elif letra_jugador.isalpha() == False:
            print("Solo puedes meter letras.")
            continue
        else:

            ### SE COMPRUEBA SI ESTÁ LA LETRA
            if letra_jugador in letras_dichas:                         # si ha dicho la letra, sale un aviso y no cuenta como fallo
                print("Ya has dicho esa letra.")
                continue
            elif letra_jugador in palabra:                             # si está
                print("¡Qué suerte! La letra está.")
            else:                                                      # si no está
                fallos = fallos + 1
                print("Nop. Llevas " + str(fallos) + "/" + str(intentos) + " fallos.")
                print(dibujos[fallos])

            ### AÑADIMOS LA LETRA A NUESTRA LISTA
            if letra_jugador not in letras_dichas:
                letras_dichas.append(letra_jugador)
            
                
            ### MOSTRAMOS RESULTADO
            resultado = mostrar_palabra(palabra, letras_dichas)
            print(resultado)

            print("Letras utilizadas: ", end="")
            for letra in letras_dichas:
                print(letra, end=", ")
            print()


            ### COMPROBACIÓN VICTORIA
            if "_" not in resultado:
                print("Enhorabuena! Has GANADO.")
                return "victoria"

    ### COMPROBAMOS SI HA PERDIDO
    if fallos == intentos:
        print("Has perdido. La palabra era:", palabra)
        return "derrota"