from metodo_pago import MetodoPago

class Efectivo(MetodoPago):
    def pagar(self, monto):
        return f"Pagado {monto} Bs en efectivo"

    def cancelar(self):
        print("Pago en efectivo cancelado")