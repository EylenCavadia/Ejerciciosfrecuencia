import pandas as pd

# Ejercicio 4: Estatura de un grupo de atletas
# Las estaturas de un grupo de atletas (en centímetros) son: 175, 180, 172, 185, 178, 190, 182, 177, 188, 183. Crea
# una tabla de frecuencias acumuladas que muestre cuántos atletas tienen cada estatura o una estatura inferior.

estaturas= [175, 180, 172, 185, 178, 190, 182, 177, 188, 183]

df = pd.DataFrame(estaturas, columns=["Estatura (cm)"])

frecuencia = df["Estatura (cm)"].value_counts().sort_index()

frecuencia_acumulada = frecuencia.cumsum()

tabla = pd.DataFrame({
    "Frecuencia": frecuencia,
    "Frecuencia Acumulada": frecuencia_acumulada
})

print(tabla)


# Ejercicio 5: Tiempo de espera en una fila
# Los tiempos de espera (en minutos) de un grupo de personas en una fila son: 5, 8, 3, 10, 6, 9, 4, 7, 11, 2. Crea una
# tabla de frecuencias acumuladas que mostrará cuántas personas esperaron cada cantidad de minutos o una
# cantidad inferior.

tiempo_espera = [5, 8, 3, 10, 6, 9, 4, 7, 11, 2]

df = pd.DataFrame(tiempo_espera, columns=["Tiempo de espera (en minutos)"])

frecuencia2 = df["Tiempo de espera (en minutos)"].value_counts().sort_index()

frecuencia_acumulada2 = frecuencia2.cumsum()

tabla2 = pd.DataFrame({
    "Frecuencia" : frecuencia2,
    "Frecuencia Acumulada" : frecuencia_acumulada2
})

print(tabla2)