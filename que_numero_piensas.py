print ("piensa un numero del 1 al 5")
numero = int(input())
index = "mmmm"
for index in range(1, 6):
    print (index)
    if index == numero:
        numero_adivinado = index
        print (f"tu numero es ......{numero_adivinado}")
        break
