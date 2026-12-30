# tipos de datos

# string (cadenas de textos)
nombre = "hola"

# int (números)
edad = 28

#float (número con decimales)
precio = 12.50

#objeto (un objeto json clave valor)
usuario = {
    "nombre": "Zuri",
    "edad": 18
}

# array (lista de cualquier cosa, puede ser objetos, números, strings)
invitados = ['Zuriel', 'Hacive', 'MenAa']

# array de objetos
invitadosDatos = [
    {
        "nombre": 'Zuri',
        "edad": 17
    },
    {
        "nombre": 'Hacive',
        "edad": 22
    },
    {
        "nombre": 'Mena',
        "edad": 18
    }
]

invitadosDatos.append({"nombre": "Gadi", "edad": 21})

# ciclo
for invitado in invitadosDatos:
    if invitado["edad"] == 18:
        print(f"Usuario {invitado['nombre']} sí pasa")
    else:
        print(f"Usuario {invitado['nombre']} no pasa")