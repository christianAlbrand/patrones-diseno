from clases.MySingleton import MySingleton
from shared.funciones import clear_screen

instancia1 = MySingleton()
instancia2 = MySingleton()
instancia3 = MySingleton()

print(f"El id de instancia1 es {instancia1.getid()}")
print(f"El id de instancia1 es {instancia2.getid()}")
print(f"El id de instancia1 es {instancia3.getid()}")