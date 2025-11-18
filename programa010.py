def ordenamiento(lista):

    if len(lista) < 2:
        return lista

    menores, medio, mayores = _partition(lista)
    print(f'DEBUG: menores: {menores}; pivote: {medio}; mayores: {mayores}')
    return ordenamiento(menores) + medio + ordenamiento(mayores)


def _partition(lista):

    pivote = lista[0]   
    menores , mayores = [], []

    for x in range(1, len(lista)):
        if lista[x] < pivote:
            menores.append(lista[x])
        else:
            mayores.append(lista[x])
    print(f'DEBUG: pivote: {pivote}; menores: {menores}; mayores: {mayores}')

    return menores, [pivote], mayores


