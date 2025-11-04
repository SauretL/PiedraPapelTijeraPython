import random

continuar_juego = True

#Funciones

def obtener_elecciones():
    opciones = ["piedra", "papel", "tijera"]   
    eleccion_jugador = input("Elegi entre piedra, papel o tijera: ")
    while eleccion_jugador != "piedra" and eleccion_jugador != "papel" and eleccion_jugador != "tijera":
        eleccion_jugador = input("Opción incorrecta. Debe elegir entre piedra, papel o tijera. Escriba su elección en minúscula: ")
    eleccion_computadora = random.choice(opciones)
    
    diccionario_elecciones = {"jugador":eleccion_jugador, "computadora":eleccion_computadora}
    
    return diccionario_elecciones

def verificar_victoria(jugador, computadora):
    print(f"Elegiste {jugador} y la computadora eligió {computadora}")
    if jugador == computadora:
        return "¡Es un empate!"
    elif (jugador == "piedra" and computadora == "papel") or (jugador == "papel" and computadora == "tijera") or (jugador == "tijera" and computadora == "piedra"):
        return "¡Perdiste!"
    else:
        return "¡Ganaste!"

def verificar_continuar():
    bandera = True
    respuesta_continuar = input("¿Desea continuar jugando? (S/N): ")
    while respuesta_continuar != "S" and respuesta_continuar != "N":
        respuesta_continuar = input("Debe contestar con una S mayúscula si desea continuar o con una N mayúscula si no desea continuar: ")
    if respuesta_continuar == "N":
        bandera = False
    return bandera

#Juego

while continuar_juego == True:
    elecciones = obtener_elecciones()
    resultado = verificar_victoria(elecciones["jugador"], elecciones["computadora"])
    print(resultado)
    continuar_juego = verificar_continuar()
print("Gracias por jugar")