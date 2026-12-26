# busquedas.py - busqueda lineal y binaria con conteo de pasos
import math
from lista_doble import ListaDoble


def busqueda_lineal(lista, documento):
    # sobre la lista doble, por documento
    return lista.buscar(documento)


def busqueda_binaria(arr, x):
    # arr tiene que venir ordenado; devuelve (posicion o -1, pasos)
    bajo = 0
    alto = len(arr) - 1
    pasos = 0
    while bajo <= alto:
        pasos += 1
        medio = (bajo + alto) // 2
        if arr[medio] == x:
            return medio, pasos
        elif arr[medio] < x:
            bajo = medio + 1
        else:
            alto = medio - 1
    return -1, pasos


def comparacion_empirica(tamanos):
    # peor caso de las dos: buscar algo que no esta (-1)
    filas = []
    for n in tamanos:
        lista = ListaDoble()
        arr = []
        for i in range(n):
            lista.insertar_final({"documento": 2 * i})
            arr.append(2 * i)
        _, p_lineal = busqueda_lineal(lista, -1)
        _, p_binaria = busqueda_binaria(arr, -1)
        filas.append((n, p_lineal, p_binaria, math.log2(n), math.floor(math.log2(n)) + 1))
    return filas
