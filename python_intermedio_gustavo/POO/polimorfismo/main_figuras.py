from rectangulo import Rectangulo
from circulo import Circulo
from triangulo import Triangulo
def main():
    rectangulo_new = Rectangulo(40, 80)
    circulo_new = Circulo(20)
    Triangulo_new = Triangulo(10,5)
    figuras = [rectangulo_new, circulo_new, Triangulo_new]

    print (sum(figura.calcular_area() for figura in figuras))

main()
#tarea agregar dos figuras mas