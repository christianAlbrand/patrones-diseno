from p5 import *
from clases.buildFactory import FactoryPersonaje

def setup():
    size(600,400)

def draw():
    background(0,0,0)
    #personaje = Personaje(250,100, (45,200,10),(30,100,20),False, 50, 60, 5)
    #personaje2 = Personaje(100,100, (45,200,10),(30,100,20),False, 20, 30, 5)
    #personaje.dibujar()
    #personaje2.dibujar()
    #personaje= Personaje()
    personaje = FactoryPersonaje().set_borde(color=(0,150,15), ancho=7)\
                .set_relleno().set_posicion(posicionx=300, posiciony=250).build()
    
    jefe = FactoryPersonaje().set_borde(color=(100,0,200))\
            .set_jefe()\
            .build()
    
    personaje.dibujar()
    jefe.dibujar()
    #personaje.dibujar()
    #background(0,0,0)#color de fondo rgb
    #stroke(29, 52, 224)#define color de linea rgb
    #strokeWeight(5)#ancho de linea en pixeles
    #fill(45, 224, 29)#define color de relleno
    #rect(0,0,100,50)#dibujar un rectangulo
    #ellipse(50,50,100,100)
run()