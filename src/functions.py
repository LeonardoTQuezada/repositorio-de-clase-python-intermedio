from menu import mensaje_menu
import classes

citas = classes.Citas("de momento nada")


def bucle_para_menu():
    while True:
        print(mensaje_menu)
        eleccion = input("Elige una opcion del menu: ").upper()
        if eleccion == "STOP":
            return None
        if eleccion == "CITA":
            resultado = citas.generar_cita()
        print(resultado)
