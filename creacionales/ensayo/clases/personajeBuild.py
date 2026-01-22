from p5 import *
class Personaje:
    def __init__(self, posicionX=100, posicionY=100, colorRelleno=(255, 255, 255), colorBorder=(0, 0, 0), esJefe=False, alto=50, ancho=50,
        anchoBorder=5):
        self._posicionX = int(posicionX)
        self._posicionY = int(posicionY)
        self._colorRelleno = tuple(colorRelleno)#RGB
        self._colorBorder = tuple(colorBorder)#RGB
        self._esJefe = bool(esJefe)
        self._alto = int(alto)
        self._ancho = int(ancho)
        self._anchoBorder = int(anchoBorder)
    

    def dibujar(self):
        strokeWeight(5)
        stroke(*self._colorBorder)
        fill(*self._colorRelleno)
        

        if self._esJefe:
            rect(self._posicionX, self._posicionY, self._ancho, self._alto)
        else:
            ellipse(self._posicionX, self._posicionY, self._ancho, self._alto)
