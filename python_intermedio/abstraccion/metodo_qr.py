from metodo_pago import MetodoPago

class Qr(MetodoPago):
    def pagar(self, monto):
        return f"Pagado {monto} Bs con Qr"