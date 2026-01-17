import uuid
import os
class MySingleton:

    _instancia = None
    _id = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(MySingleton, cls).__new__(cls)
            cls._id = uuid.uuid4()
        return cls._instancia


    def getid(self):
        return self._id
    
    def __str__(self):
        return f"Nombre: {self._nombre}"

mysingleton = MySingleton()
mysingleton2 = MySingleton()

#print(mysingleton.getNombre())

os.system("cls")
print(mysingleton.getid())
print(mysingleton2.getid())
