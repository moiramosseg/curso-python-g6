#enumerar
"""frutas = [
    "manzana", "pera", "plátano", "banana", "naranja",
    "mandarina", "limón", "lima", "pomelo", "fresa",
    "frutilla", "frambuesa", "mora", "arándano", "zarzamora",
    "uva", "sandía", "melón", "piña", "mango",
    "papaya", "kiwi", "durazno", "melocotón", "ciruela",
    "cereza", "damasco", "albaricoque", "higo", "granada",
    "maracuyá", "guayaba", "chirimoya", "guanábana", "tuna",
    "pitahaya", "lichi", "carambola", "membrillo", "caqui",
    "níspero", "coco", "palta", "aguacate", "castaña",
    "almendra", "nuez", "avellana", "pistacho", "maní",
    "cacahuate", "dátil", "arándano rojo", "grosella", "saúco",
    "endrina", "escaramujo", "guinda", "acerola", "camu camu",
    "lúcuma", "mamey", "zapote", "chicozapote", "nance",
    "capulí", "uvilla", "aguaje", "borojó", "copoazú",
    "cupuaçu", "noni", "mangostán", "rambután", "durian",
    "yaca", "jackfruit", "pan de fruta", "tamarindo", "algarroba",
    "caimito", "anón", "saramuyo", "marulo", "curuba",
    "taxo", "feijoa", "babaco", "pepino dulce", "melón pepino",
    "chayote", "calabaza", "tomate de árbol", "tamarillo", "physalis",
    "baya de goji", "espino amarillo", "morera", "arándano azul", "uva espinosa"
]

print("Cantidad de frutas:", len(frutas))
for i, fruta in enumerate(frutas, 1):
    print(i, fruta)"""

#recorrer 2 listas
nombres = [
    "Ana", "Bruno", "Camila", "Diego", "Elena", "Fernando",
    "Gabriela", "Hugo", "Isabela", "Javier", "Karla", "Luis",
    "Mariana", "Nicolás", "Olivia", "Pablo", "Quiteria", "Rodrigo",
    "Sofía", "Tomás", "Úrsula", "Valentina", "Walter", "Ximena"
]

notas = [
    85, 92, 78, 95, 88, 74,
    91, 83, 96, 70, 89, 94,
    82, 76, 90, 87, 79, 93,
    84, 80, 97, 75, 86, 91
]

class Estudiante:
    
    def __init__(self, nombre, nota):
        self.__nombre = nombre
        self.__nota = nota
    
    def get_nota(self):
        return self.__nota
    
    def get_nombre(self):
        return self.__nombre
    
    estudiantes = []

    for nombre, nota in zip(nombres, notas):
        estudiante = Estudiante(nombre, nota)
        estudiantes.append(estudiante)

    print(estudiantes[0].get_nombre(), estudiantes[0].get_nota())