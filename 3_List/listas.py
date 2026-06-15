print("\033c")

#Ejemplo 1 Crear una lista de numeros e imprimir el contenido
numeros=[23,33,45,8,24,0,100]
print(numeros)
#no querer hacer algo con la posicion
lista="["
for i in numeros:
    lista=lista+str(i)+"," 
    lista+=f"{i}, "
print(lista+"]")

#querer hacer algo con la posicion
lista="["
for i in range(0,len(numeros)): 
    lista+=f"{numeros[i]}, "
print(lista+"]")

#hacerlo con un while
lista=""
i=0
while i < len(numeros): 
    lista+=f"{numeros[i]}, "
    i+=1
print("["+lista+"]")

#Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra 
#1er forma

palabras=["UTD","tercer","cuatrimestre","TI"]
palabra=input("ingresa una palabra uwu: ").strip()


if palabra in palabras:
    print(f"encontre la palabra ewe/ {palabra}")
else:
    print(f"ño che pudo T-T encontrar {palabra}")


#2DA FORMA
palabras=["UTD","tercer","cuatrimestre","TI"]
palabra=input("ingresa una palabra uwu: ").strip()
encontro=False
for i in palabras:
    if i==palabra:
        encontro=True
if encontro:
    print(f'encontre la palabra uwu/ {palabra}')
else:
     print(f' no encontre {palabra}')

#3er FORMA
#con un len
palabras=["UTD","tercer","cuatrimestre","TI"]
palabra=input("ingresa una palabra uwu: ").strip()
encontro=False
for i in range(0,len(palabras)):
    if palabras[i]==palabra:
        encontro=True
if encontro:
    print(f'encontre la palabra uwu/ {palabra}')
else:
     print(f' no encontre {palabra}')
         
#4ta FORMA con un while 
palabras = ["UTD", "tercer", "cuatrimestre", "TI"]
palabra = input("ingresa una palabra uwu: ").strip()
encontro = False
i = 0

while i < len(palabras):
    if palabras[i] == palabra:
        encontro = True
    i += 1

if encontro:
    print(f'encontre la palabra uwu/ {palabra}')
else:
    print(f'aprende a escribir porfa, no encontre {palabra}')

print(f"La lista de palabras es: {palabras}")

#Ejemplo 3 Añadir elementos a la lista
#opcion 1
lista=[]
true=True
while true:
    lista.append(input("Dame un valor: ").strip())
    true=input("ingrese true o false para continuar: ").strip()
    if true=="false":
        true=False
print(lista)

#opcion 2
lista=[]
true="True"
while true=="True":
    lista.append(input("Dame un valor: ").strip())
    true=input("ingrese true o false para continuar: ").strip().lower()

print(lista)


#Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda

print("\033c")
agenda=[
            ["senku","566468"],
            ["gon","48653"],
            ["shinji","5454684"]
        ]
#print(agenda)

for i in agenda:
    print(i)

lista=""
for r in range(0,3):
    for c in range(0,2):
        lista+=f"{agenda[r][c]}, " 
    lista+="\n"
        
print(lista)