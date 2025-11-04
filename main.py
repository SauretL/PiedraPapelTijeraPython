import random

def obtener_elecciones():
    opciones = ["piedra", "papel", "tijera"]   
    eleccion_jugador = input("Elegi entre piedra, papel o tijera.")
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
    
elecciones = obtener_elecciones()

resultado = verificar_victoria(elecciones["jugador"], elecciones["computadora"])
print(resultado)