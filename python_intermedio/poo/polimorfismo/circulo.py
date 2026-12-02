class Circulo:
    def __init__(self, radio):
        self.__pi = 3.1416
        self.__radio = radio

    def calcular_area(self):
        return self.__pi * self.__radio ** 2
    