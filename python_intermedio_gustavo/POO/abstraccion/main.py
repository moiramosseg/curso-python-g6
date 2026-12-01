#from abc import ABC, abstractmethod
from efectivo  import Efectivo
from qr import QR
from tarjeta import Tarjeta 
def main():
    pago_efectivo = Efectivo()
    print (pago_efectivo.pagar (3890))

main()