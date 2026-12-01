from pago import MetodoPago

class Efectivo(MetodoPago):
    def cancelar(self):
        print ("pagar")

    def pagar(self, monto):
        return f"pagado {monto} Bs"