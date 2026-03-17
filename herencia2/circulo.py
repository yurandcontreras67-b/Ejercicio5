from herencia1.figura import Figura

class Circulo(Figura):
    def __init__(self, color, radio):
        super().__init__(color)
        self.radio = radio

    def dibujar(self):
        print("Dibujando círculo...")

    def __str__(self):
        return "Color: " + self.color + " Radio: " + str(self.radio)

    def mostrar(self):
        super().mostrar()
        print("Radio:", self.radio)