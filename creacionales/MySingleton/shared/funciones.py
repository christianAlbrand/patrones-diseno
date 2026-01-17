# Nombre alumno: Christian Albrand Aguirre
# Grupo: 08IDPRMA
# Nombre de practica: Menu
# Fecha: 16 Enero 2026
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def esNumero(valor):
    try:
        int(valor)
        return True
    except:
        return False

def esValido(valor, rangoInicial, rangoFinal):
    return True if (valor >= rangoInicial and valor <= rangoFinal) else False

# menu de clase
# def menu():
#     clear_screen()
#     print("1. Sumar")
#     print("2. Resta")
#     print("3. Division")
#     print("0. Salir")
#     capturado = input("Selecciona una opcion: ")
#     if not esNumero(capturado):
#         print("Opcion no valida")
#         input("Presiona ENTER para continuar...")
#         return menu()
#     else:
#         return int(capturado)

# menu actualizado
def menu(opciones):
    clear_screen()

    for i, opcion in enumerate(opciones, 1):
        print(f"{i}. {opcion}")
    print("0. Salir")

    opcSeleccionada = input("Selecciona una opcion: ")
    if not esNumero(opcSeleccionada):
        print("Opcion no valida")
        input("Presiona ENTER para continuar...")
        return menu(opciones)
    else:
        return int(opcSeleccionada)
    

def operacion(tipo):
    v1 = input("Ingresa el primer valor: ")
    v2 = input("Ingresa el segundo valor: ")
    
    if not esNumero(v1) or not esNumero(v2):
        return "Error: Debes ingresar valores numéricos!!"
    
    v1 = int(v1)
    v2 = int(v2)
    
    if tipo == "suma":
        total = v1 + v2
        simbolo = "+"
        nombre = "suma"
    elif tipo == "resta":
        total = v1 - v2
        simbolo = "-"
        nombre = "resta"
    elif tipo == "division":
        if v2 == 0:
            return "Error: No se puede dividir entre cero"
        total = v1 / v2
        simbolo = "/"
        nombre = "division"
    
    return f"El total de la {nombre} de {v1} {simbolo} {v2} es: {total}"

if __name__ == "__main__":
    opciones = ["Suma", "Resta", "Division"]
    operaciones = {1: "suma", 2: "resta", 3: "division"}
    
    seleccion = menu(opciones)
    while seleccion != 0:
        if seleccion in operaciones:
            print(operacion(operaciones[seleccion]))
            input("Presiona ENTER para continuar...")
        else:
            print("No es una opcion valida")
            input("Presiona ENTER para continuar...")
        seleccion = menu(opciones)
    print("Programa finalizado...")