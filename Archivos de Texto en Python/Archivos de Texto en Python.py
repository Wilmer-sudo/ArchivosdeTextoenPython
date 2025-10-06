# ---------------------------------------------
# Tarea: Trabajo con Archivos de Texto en Python
# Autor: Wilmer Ruperto Aucatoma Quishpe
# Fecha: 5 de octubre de 2025
# ---------------------------------------------

# -------------------------------
# 1. Escritura de Archivo de Texto
# -------------------------------

# Creamos (o abrimos si ya existe) un archivo llamado "my_notes.txt"
# y escribimos algunas notas personales dentro de él.
with open("my_notes.txt", "w") as file:
    file.write("Primera nota: Aprender a manejar archivos en Python.\n")
    file.write("Segunda nota: Recordar siempre cerrar los archivos después de usarlos.\n")
    file.write("Tercera nota: Practicar la lectura línea por línea con readline().\n")

print("Archivo 'my_notes.txt' creado y escrito correctamente.\n")

# -------------------------------
# 2. Lectura de Archivo de Texto
# -------------------------------

# Abrimos el archivo en modo lectura ("r") para leer su contenido.
file = open("my_notes.txt", "r")

print("Contenido del archivo leído línea por línea:\n")

# Leemos cada línea del archivo una por una con readline()
# hasta que no queden más líneas por leer.
linea = file.readline()
while linea:
    print(linea.strip())  # strip() elimina los saltos de línea innecesarios
    linea = file.readline()

# -------------------------------
# 3. Cierre de Archivo
# -------------------------------

file.close()
print("\nArchivo cerrado correctamente.")
