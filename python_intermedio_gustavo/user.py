#usuario de whatsap
class user:
    def __init__(self, nombre, nro_telf):
        self.nombre = nombre
        self.nro_telf = nro_telf

    def online(self):
        print ("estoy en linea")

    def offline(self):
        print("estoy fuera de linea")


luis = user("luis", 6982505)
(luis.offline())