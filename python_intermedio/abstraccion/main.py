from metodo_tarjeta import Tarjeta
from metodo_qr import Qr
from metodo_efectivo import Efectivo

def main():
    pago_tarjeta = Tarjeta()
    pago_qr = Qr()
    pago_efectivo = Efectivo()

    print(pago_tarjeta.pagar(6767))
    print(pago_qr.pagar(7676))
    print(pago_efectivo.pagar(6677))


if __name__ == "__main__":
    main()
