# merge_sort.py - ordenamiento divide y venceras hecho a mano
import csv
import os


def merge_sort(lista, clave=lambda x: x):
    if len(lista) <= 1:
        return lista[:]
    medio = len(lista) // 2
    izq = merge_sort(lista[:medio], clave)
    der = merge_sort(lista[medio:], clave)
    return mezclar(izq, der, clave)


def mezclar(izq, der, clave):
    res = []
    i = 0
    j = 0
    while i < len(izq) and j < len(der):
        if clave(izq[i]) <= clave(der[j]):
            res.append(izq[i])
            i += 1
        else:
            res.append(der[j])
            j += 1
    # lo que sobre ya esta ordenado, se pega al final
    res.extend(izq[i:])
    res.extend(der[j:])
    return res


def exportar_csv(registros, ruta, campos):
    carpeta = os.path.dirname(ruta)
    if carpeta:
        os.makedirs(carpeta, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(registros)
