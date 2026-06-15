print("\033c")

def ob_prom (cal1,cal2,cal3):
    prom=(cal1+cal2+cal3)/3
    return prom

cal1=float(input("calificacion 1: "))
cal2=float(input("calificacion 2: "))
cal3=float(input("calificacion 3: "))
resul=ob_prom(cal1,cal2,cal3)

print(f'{resul}')