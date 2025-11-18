def busqueda(lista, x):

    i=0 
    for z in lista:
        if z==x:
            return i
        i+=1

    return -1

    #busqueda lineal devuelve posicion del elemento o caso contrario devuelve -1