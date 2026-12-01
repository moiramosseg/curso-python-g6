from cuenta_bancaria import cuentaBancaria

def main():
    cuenta_Moises = cuentaBancaria("Cta moises")
    monto = 1000
    cuenta_Moises.depositar(monto)
    print (cuenta_Moises.__saldo)

    #mal no se debe mutar al objeto
    #cuenta_Moises.titular = "luis"
    #privado

main()