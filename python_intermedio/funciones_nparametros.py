
 #tuplasde
#args
def sumar(*numeros):
    total = 0
    for numero in numeros:
        total += numero

    return total

print (sumar(1,78,3,4,))

#kwargs

def persona(**personas):
    for key, valor in personas.items():
        print(key, valor)

new_persona = persona(nombre = "moises", edad = 56)

print (new_persona)

#personita = {nombre = "moises", edad = 56}

class Persona:
     def __init__(self, nombre, edad):
         self.nombre = nombre
         self.edad = edad

