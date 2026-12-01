from animal import Animal
class Perro(Animal):
    def __init__(selft, nombre, raza):
        super().__init__(nombre) #super llama a la clase padre
        selft.raza = raza 

    #sobreescritura de metodos 

    def hablar(selft):
        return "guau guau"

    