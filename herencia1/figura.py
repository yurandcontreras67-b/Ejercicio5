class Figura:
    def __init__(self, color):
        self.color = color

    def dibujar(self):
        print("Dibujando figura...")

    def establecerColor(self, color):
        print("Estableciendo color...")
        self.color = color

    def obtenerColor(self):
        print("Obteniendo color...")
        return self.color

    def __str__(self):
        return "Color: " + self.color

    def mostrar(self):
        print("Color:", self.color)