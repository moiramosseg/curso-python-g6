class Rectangulo:
    def __init__(self, base, altura):
        self.__base = base
        self.__altura = altura #tipados de clase privada .__

    def calcular_area(self):
        return self.__base * self.__altura
    
        
        