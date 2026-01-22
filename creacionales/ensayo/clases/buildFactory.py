from clases.personajeBuild import Personaje
class FactoryPersonaje:
    def __init__(self):
        self.personaje=Personaje()
    
    def set_borde(self, color=(0,0,0), ancho=7):
        self.personaje._colorBorder = color
        self.personaje._anchoBorder = ancho
        return self

    def set_jefe(self):
        self.personaje._esJefe = True
        return self
    
    def set_relleno(self, colorRelleno=(100,70,50)):
        self.personaje._colorRelleno = colorRelleno
        return self

    def set_dimenciones(self, ancho=50, alto=70):
        self.personaje._ancho = ancho
        self.personaje._alto = alto
        return self
    
    def set_posicion(self, posicionx=100, posiciony=150):
        self.personaje._posicionX = posicionx
        self.personaje._posicionY = posiciony
        return self
    
    def build(self):
        return self.personaje