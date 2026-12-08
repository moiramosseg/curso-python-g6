#sin comprehesions
cuadrados = []
for numero in range (1, 6):
    cuadrados.append(numero ** 2)

print (cuadrados) 

#con comprehesions
cubicos = [numero ** 3 for numero in range(1,6)]
print (cubicos)

