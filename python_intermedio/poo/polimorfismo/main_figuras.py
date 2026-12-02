from circulo import Circulo
from rectangulo import Rectangulo

def main():
    rectangulo_new = Rectangulo(40, 80)
    circulo_new = Circulo(20)
    figuras = [rectangulo_new, circulo_new]

    print(rectangulo_new.calcular_area())
    print(circulo_new.calcular_area())

    print(sum(figura.calcular_area() for figura in figuras))


main()