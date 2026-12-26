# lista_doble.py - nodos y operaciones de la lista doblemente enlazada

class Nodo:
    def __init__(self, dato):
        self.dato = dato      # aqui va el diccionario del cliente
        self.ant = None
        self.sig = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def __len__(self):
        return self.tamano

    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = self.cola = nuevo
        else:
            nuevo.sig = self.cabeza
            self.cabeza.ant = nuevo
            self.cabeza = nuevo
        self.tamano += 1
        return nuevo

    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cola is None:
            self.cabeza = self.cola = nuevo
        else:
            nuevo.ant = self.cola
            self.cola.sig = nuevo
            self.cola = nuevo
        self.tamano += 1
        return nuevo

    def recorrer_adelante(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.sig

    def recorrer_atras(self):
        actual = self.cola
        while actual is not None:
            yield actual.dato
            actual = actual.ant

    def buscar(self, documento):
        # devuelve (nodo, pasos); una comparacion por nodo visitado
        pasos = 0
        actual = self.cabeza
        while actual is not None:
            pasos += 1
            if actual.dato["documento"] == documento:
                return actual, pasos
            actual = actual.sig
        return None, pasos

    def eliminar(self, nodo):
        # se acomodan los enlaces de los vecinos y el nodo queda suelto
        if nodo.ant is not None:
            nodo.ant.sig = nodo.sig
        else:
            self.cabeza = nodo.sig
        if nodo.sig is not None:
            nodo.sig.ant = nodo.ant
        else:
            self.cola = nodo.ant
        nodo.ant = None
        nodo.sig = None
        self.tamano -= 1
