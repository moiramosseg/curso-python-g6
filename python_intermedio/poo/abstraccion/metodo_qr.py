from metodo_pago import MetodoPago


class QR(MetodoPago):
    def pagar(self, monto):
        return f"Pagado {monto} Bs con QR"