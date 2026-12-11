# Importamos la librería para generar caracteres aleatorios
import random

# Definimos los caracteres que se pueden utilizar
caracter = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@#$%&*"

# Inicializamos la contraseña vacía
password = ""

# Variable que indica el nivel de seguridad
seguridad = "insegura"

# Solicitamos al usuario la longitud de la contraseña
long_pass = int(input("Ingrese la longitud de la contraseña: "))

# Comprobamos que la longitud sea de al menos 6 caracteres
if long_pass < 6:
    print("Inseguro")
    long_pass = long_pass
    seguridad = "insegura"
else:
    seguridad = "segura"

# Generamos la contraseña utilizando un ciclo repetitivo
for i in range(long_pass):
    caracteres_aleatorio = random.choice(caracter)
    password = password + caracteres_aleatorio

# Mostramos el resultado final
print("---------------------------------------")
print("Su contraseña", seguridad, "generada es:", password)
print("---------------------------------------")