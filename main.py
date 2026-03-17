from herencia2.circulo import Circulo
from herencia2.triangulo import Triangulo
from herencia2.rectangulo import Rectangulo

def main():

    c = Circulo("Rojo", 5)
    c.dibujar()
    c.mostrar()
    print(c.obtenerColor())

    print("-------------------")

    t = Triangulo("Azul", 10, 8)
    t.dibujar()
    t.mostrar()
    print(t.obtenerColor())

    print("-------------------")

    r = Rectangulo("Verde", 0, 0, 4, 6)
    r.dibujar()
    r.mostrar()
    print(r.obtenerColor())

if __name__ == "__main__":
    main()