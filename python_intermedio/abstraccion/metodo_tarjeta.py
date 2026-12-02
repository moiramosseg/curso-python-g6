from metodo_pago import MetodoPago

class Tarjeta(MetodoPago):
    def pagar(self, monto):
        return f"Pagado {monto} Bs con tarjeta"