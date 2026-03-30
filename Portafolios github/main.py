#Lista para guardar gastos
gastos = []

#Pregunta al usuario cantidad de gastos a ingresar
cantidad = int(input("¿Cuántos gastos quieres ingresar?:"))

#Se ingresa cada gasto
for i  in range(cantidad):
    categoria = input("Ingresa la categoría:")
    monto = int(input("Ingresa el monto:"))
    gastos.append((categoria, monto))

    #Se muestra la lista completa
print("\nLista de gastos:", gastos)

#Se calcula el total
total = 0
for categoria, monto in gastos:
    total += monto
print("Total de gastos:", total)

#Se calcula el promedio
promedio = total / len(gastos)
print("Promedio de gastos:", promedio)

#Encontrar gasto maximo
gasto_max = gastos[0][1]
categoria_max = gastos[0][1]

for categoria, monto in gastos:
    if monto > gasto_max:
        gasto_max = monto 
        categoria_max = categoria
print("Gasto más alto:", categoria_max, "-", gasto_max)

#Encontrar gasto minimo
gasto_min = gastos[0][1]
categoria_min = gastos[0][1]
for categoria, monto in gastos:
    if monto < gasto_min:
        gasto_min = monto
        categoria_min = categoria
print("Gasto más bajo:", categoria_min, "-", gasto_min)