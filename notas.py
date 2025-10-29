# Gestor de notas

alumnos = {
    'Ana' : 8.5,
    'Luis' : 7.0,
    'Clara' : 9.2
}

# nueva funcionalidad
def calcular_media(diccionario):
    return sum(diccionario.values()) / len(diccionario)

print('Listado de alumnos y notas')
for nombre, nota in alumnos.items():
    print(f'{nombre}: {nota}')

print(f'\nNota media del grupo: {calcular_media(alumnos):.2f}')