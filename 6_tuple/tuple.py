'''  

  Las tuplas se utilizan para almacenar varios elementos en una sola variable.

   Una tupla es una colección ordenada e inmutable .

   Las tuplas se escriben entre paréntesis.

'''


print("\033c")

paises1={"Mexico","Canada","EUA"}

print(paises1)

varios=("hola",True,33,3.1416)
print(paises1)
print(varios)

for i in paises1:
  print(i)

for i in range(0,len(paises1)):
  print(paises1[i])

print(f"El pais que ajkkdnkja la copa es {(paises1[0])}")

i=0
while i<3:
  print(paises1[i])
  i+=1

print("\033c")
edades=(23,24,18,20,20,23,24,19,24)

cuantos=edades.count(24)
print(cuantos)

#crea un programa que me lea un numero y me diga en que posicion

###utilizando sets

num=int(input("Ingrese un numero: ").strip())
posiciones=[]
for i in range(0,len(edades)):
  if edades[i]==num:
    posiciones.append(i)

for i in posiciones:
  print(f"el numero {num} se encontro en la posicion {i}")

###utilizando tuplas
num=int(input("Ingrese un numero: ").strip())
posiciones={""}
posicoines.clear()
for i in range(0,len(edades)):
  if edades[i]==num:
    posiciones.add(i)
posiciones=tuple(posiciones)
for i in posiciones:
  print(f"el numero {num} se encontro en la posicion {i}")


