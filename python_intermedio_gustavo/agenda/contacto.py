class contacto:
    def __init__ (self, nombre, nro_telf, correo):
        self.nombre = nombre
        self.nro_telf = nro_telf
        self.correo = correo 

    def actualizar_nombre (self,nombre_nuevo):
        self.nombre = nombre_nuevo

    def actualizar_telefono (self,telefono_nuevo):
        self.telefono = telefono_nuevo

    def actualizar_correo (self,correo_nuevo):
        self.correo = correo_nuevo

contacto_moises = contacto("moises",7869492, "moises@gmail.com")
print (contacto_moises)
contacto_moises.actualizar_nombre("Moises Ramos Segovia")
print (contacto_moises)