frutas = [
    "manzana", "plátano", "naranja", "fresa", "uva", "sandía", "melón", "piña", "mango", "pera",
    "durazno", "kiwi", "limón", "lima", "cereza", "ciruela", "arándano", "frambuesa", "mora", "papaya",
    "coco", "guayaba", "maracuyá", "granada", "higo", "mandarina", "toronja", "pomelo", "chirimoya", "guanábana",
    "litchi", "carambola", "membrillo", "níspero", "caqui", "tuna", "pitahaya", "rambután", "mangostán", "maracuyá amarillo",
    "aceituna", "aguacate", "almendra", "avellana", "nuez", "castaña", "pistacho", "cacahuate", "dátil", "ciruela pasa",
    "uva pasa", "arándano rojo", "zarzamora", "grosella", "saúco", "acerola", "camu camu", "lucuma", "mamey", "zapote",
    "noni", "yaca", "durian", "feijoa", "tamarindo", "algarroba", "bao", "yuzu", "bergamota", "cidra",
    "kumquat", "tangelo", "clementina", "manzana verde", "pera de agua", "melocotón", "nectarina", "paraguayo", "plátano macho", "banano",
    "guineo", "naranja sanguina", "limón real", "limón sutil", "lima dulce", "granadilla", "taxo", "curuba", "uchuva", "aguaymanto",
    "borojó", "copoazú", "cupuaçu", "açaí", "baya de goji", "espino amarillo", "morinda", "jaboticaba", "pequi", "pepa de pan"
]

print(len(frutas))  # Muestra 100

#for i, fruta in enumerate(frutas, 1):
#    print(i, fruta)


# Recorrer 2 listas
nombres = [
    "Mateo", "Valentina", "Santiago", "Sofía", "Sebastián", "Camila",
    "Alejandro", "Lucía", "Diego", "Martina", "Nicolás", "Valeria",
    "Samuel", "Mariana", "Gabriel", "Daniela", "Joaquín", "Victoria",
    "Lucas", "Gabriela", "Tomás", "Natalia", "Andrés", "Paula"
]
notas = [
    85, 92, 68, 95, 74, 88,
    51, 90, 79, 83, 62, 97,
    70, 81, 55, 89, 76, 94,
    64, 86, 72, 91, 58, 84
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

    #print(nombre, nota)

print(estudiantes[1].get_nombre(), estudiantes[1].get_nota())


