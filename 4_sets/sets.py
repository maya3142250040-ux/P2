"""
 Sets.- 
  Es un tipo de datos para tener una coleccion de valores pero no tiene ni indice ni orden

  Set es una colección desordenada, inmutable* y no indexada. No hay miembros duplicados.
"""
print("\033c")
set1={"hola","123",123,"mexico","holanda","rusia","chile",707}
set1.add("LO QUIERO!")
print(set1)
set1.pop()
print(set1)

#ejemplo Crear un programa que solicite los email de los alumnos de la UTD almacenar en una lista y posteriormente mostrar en pantalla los email sin duplicados
print("\033c")
#Solucion 1
mails={""}
resp="S"
while resp=="S":
  mails.add(input("ingrese su correo: "))
  resp=input("desea ingresar otro correo?S/N: ").strip().upper()
  

print(mails)


  



