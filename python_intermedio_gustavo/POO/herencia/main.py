from perro import Perro
from gato import Gato
from vaca import Vaca
def main():
    Gaturro = Gato("Peluza", "siames")
    cachorro = Perro ("Dalto", "pastor aleman")
    vaquita = Vaca ("Lola", "holstein")

    print (f"soy un {Gaturro.hablar()}, nombre {Gaturro.nombre}")
    print (f"soy un {cachorro.hablar()}, nombre {cachorro.nombre}")
    print (f"soy un {vaquita.hablar()}, nombre {vaquita.nombre}")
main()