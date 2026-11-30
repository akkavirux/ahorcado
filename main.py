########################################
#    CREADO POR: Víctor García         #
#    FECHA: 30/11/2026                 #
#    VERSIÓN: 1.0                      #
########################################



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


palabra = elegir_palabra()                                                   # llamamos a nuestra función que nos elige una palabra al azar
letras_dichas = []

fallos = 0

# print(palabra)          # PARA COMPROBACIÓN

while fallos < 6:

    ### SE LE PIDE UNA LETRA y SE COMPRUEBA EL INPUT
    letra_jugador = input("Mete una letra: ").lower()

    if len(letra_jugador) > 1:
        print("Solo puedes meter una letra.")
    elif len(letra_jugador) == 0:
        print("Debes meter una letra.")
    elif letra_jugador.isalpha() == False:
        print("Solo puedes meter letras.")
    else:

        ### SE COMPRUEBA SI ESTÁ LA LETRA
        if letra_jugador in letras_dichas:                         # si ha dicho la letra, sale un aviso y no cuenta como fallo
            print("Ya has dicho esa letra.")
        elif letra_jugador in palabra:                             # si está
            print("¡Qué suerte! La letra está.")
        else:                                                      # si no está
            fallos = fallos + 1
            print("Nop. Llevas " + str(fallos) + "/6 fallos.")
            print(dibujos[fallos])

        ### AÑADIMOS LA LETRA A NUESTRA LISTA
        if letra_jugador not in letras_dichas:
            letras_dichas.append(letra_jugador)
        
            
        ### MOSTRAMOS RESULTADO
        resultado = mostrar_palabra(palabra, letras_dichas)
        print(resultado)


        ### COMPROBACIÓN VICTORIA
        if "_" not in resultado:
            print("Enhorabuena! Has GANADO.")
            break

### COMPROBAMOS SI HA PERDIDO
if fallos == 6:
    print("Has perdido. La palabra era:", palabra)