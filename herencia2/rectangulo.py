from herencia1.figura import Figura

class Rectangulo(Figura):
    def __init__(self, color, x1, y1, x2, y2):
        super().__init__(color)
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def dibujar(self):
        print("Dibujando rectángulo...")

    def __str__(self):
        return "Color: " + self.color + " P1: (" + str(self.x1) + "," + str(self.y1) + ") P2: (" + str(self.x2) + "," + str(self.y2) + ")"

    def mostrar(self):
        super().mostrar()
        print("Punto1:", self.x1, self.y1)
        print("Punto2:", self.x2, self.y2)