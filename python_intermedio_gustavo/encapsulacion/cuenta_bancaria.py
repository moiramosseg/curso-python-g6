class cuentaBancaria:
    def __init__(self, titular, saldo = 0, ):
        self.__titular = titular
        self.__saldo = saldo #dato privado __
       
        @property #dato de inyeccion 
        def saldo (self):
            return self.__saldo

        @property
        def titular(self):
            return self.__titular

        #metodo privado
        def __sumar__ ():
            print ("metodo privado")

        #metodo publico
        def depositar(self, monto):
            if monto <= 0:
                raise ValueError("Monto inválido")
            self.__saldo += monto

        #metodo protegido
        def _restar_(self):
            print ("metodo protegido")