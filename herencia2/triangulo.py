from herencia1.figura import Figura

class Triangulo(Figura):
    def __init__(self, color, base, altura):
        super().__init__(color)
        self.base = base
        self.altura = altura

    def dibujar(self):
        print("Dibujando triángulo...")

    def __str__(self):
        return "Color: " + self.color + " Base: " + str(self.base) + " Altura: " + str(self.altura)

    def mostrar(self):
        super().mostrar()
        print("Base:", self.base)
        print("Altura:", self.altura)