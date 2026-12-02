
from metodo_pago import MetodoPago


class MetodoEfectivo(MetodoPago):
    def cancelar(self):
        print ("pagar")

    def pagar(self, monto):
        print (f"Se pago {monto} Bs. ")