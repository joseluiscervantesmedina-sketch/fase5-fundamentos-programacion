# Jose Luis Cervantes Medina
# Grupo: 57
# Programa: Fundamentos de programacion 213022
# Codigo fuente de autoria propia
# Solucion al problema #1 Fase 5

# ---------------------------------------------------
# MATRIZ CON LOS DATOS DE LAS SESIONES
# Cada fila contiene:
# [ID Cliente, Duracion en segundos, Cantidad de clics]
# ---------------------------------------------------

sesiones = [

    [101, 250, 12],
    [102, 45, 2],
    [103, 130, 5],
    [104, 300, 15],
    [105, 80, 1]

]

# ---------------------------------------------------
# FUNCION PARA CLASIFICAR EL NIVEL DE COMPROMISO
# Esta funcion recibe:
# - duracion
# - clics
# y retorna:
# Alto, Medio o Bajo
# ---------------------------------------------------

def clasificar_compromiso(duracion, clics):

    # Si la duracion es mayor a 180
    # y los clics son mayores a 8
    # el compromiso es alto

    if duracion > 180 and clics > 8:

        return "Alto"

    # Si la duracion es menor a 60
    # o los clics son menores a 3
    # el compromiso es bajo

    elif duracion < 60 or clics < 3:

        return "Bajo"

    # Si no cumple ninguna condicion anterior
    # el compromiso sera medio

    else:

        return "Medio"

# ---------------------------------------------------
# MOSTRAR EL INFORME FINAL
# ---------------------------------------------------

print("======================================")
print(" INFORME DE COMPROMISO DE CLIENTES ")
print("======================================")

# usamos un ciclo for para recorrer la matriz

for sesion in sesiones:

    # guardamos cada dato en variables
    # para trabajar mejor la informacion

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # llamamos la funcion para obtener
    # la clasificacion del cliente

    clasificacion = clasificar_compromiso(duracion, clics)

    # mostramos la informacion en pantalla

    print("Cliente:", id_cliente)
    print("Duracion:", duracion, "segundos")
    print("Cantidad de clics:", clics)
    print("Nivel de compromiso:", clasificacion)

    print("--------------------------------------")

# fin del programa