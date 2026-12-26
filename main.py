# main.py - menu principal del Banco UV
import math
import os
import sqlite3
import sys
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)

from db.crear_bd import crear_bd
from lista_doble import ListaDoble
from busquedas import busqueda_lineal, busqueda_binaria, comparacion_empirica
from merge_sort import merge_sort, exportar_csv

RUTA_BD = os.path.join(BASE, "banco.db")
RUTA_CSV = os.path.join(BASE, "salida", "clientes_ordenados.csv")
CAMPOS = ["id", "documento", "nombre", "apellidos", "telefono", "correo"]


def pedir(msg):
    valor = input(msg)
    if not sys.stdin.isatty():
        print(valor)   # si la entrada viene de un archivo se imprime lo que se "escribio"
    return valor.strip()


def conectar():
    conn = sqlite3.connect(RUTA_BD)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn


def cargar_lista(conn):
    lista = ListaDoble()
    for fila in conn.execute("SELECT * FROM clientes ORDER BY id"):
        lista.insertar_final(dict(fila))
    return lista


def pedir_documento():
    txt = pedir("Documento del cliente: ")
    if not txt.isdigit():
        print("El documento debe ser un número.")
        return None
    return int(txt)


def mostrar_cliente(conn, c):
    print(f"  {c['nombre']} {c['apellidos']} | Doc: {c['documento']} | Tel: {c['telefono']} | {c['correo']}")
    cuentas = conn.execute("SELECT numero, tipo, saldo FROM cuentas WHERE cliente_id = ?", (c["id"],)).fetchall()
    if not cuentas:
        print("  (sin cuentas)")
    for cu in cuentas:
        print(f"    Cuenta {cu['numero']} ({cu['tipo']}): ${cu['saldo']:,.0f}")


def mostrar_menu():
    print()
    print("=== BANCO UV ===")
    print("  1) Crear / regenerar la base de datos (datos iniciales)")
    print("  2) Recargar clientes desde la BD a la lista doble")
    print("  3) Recorrer lista adelante (cabeza -> cola)")
    print("  4) Recorrer lista atras (cola -> cabeza)")
    print("  5) Consultar cliente (datos y saldos)")
    print("  6) Agregar cliente")
    print("  7) Eliminar cliente")
    print("  8) Busqueda lineal por documento")
    print("  9) Busqueda binaria por documento")
    print(" 10) Comparar pasos vs n y vs log2(n)")
    print(" 11) Ordenar con Merge Sort y exportar CSV")
    print(" 12) Deposito / retiro / historial")
    print("  0) Salir")


def recorrer(lista, adelante):
    txt = pedir("¿Cuántos clientes mostrar? (enter = 10): ")
    cuantos = int(txt) if txt.isdigit() else 10
    gen = lista.recorrer_adelante() if adelante else lista.recorrer_atras()
    vistos = 0
    for c in gen:
        if vistos >= cuantos:
            break
        print(f"  {c['id']:>3} | {c['documento']:>10} | {c['apellidos']}, {c['nombre']}")
        vistos += 1
    print(f"(mostrando {vistos} de {len(lista)} clientes)")


def consultar(conn, lista):
    doc = pedir_documento()
    if doc is None:
        return
    nodo, pasos = busqueda_lineal(lista, doc)
    if nodo is None:
        print(f"No hay ningún cliente con documento {doc}.")
        return
    mostrar_cliente(conn, nodo.dato)


def agregar(conn, lista):
    doc = pedir_documento()
    if doc is None:
        return
    nodo, _ = busqueda_lineal(lista, doc)
    if nodo is not None:
        print("Ya existe un cliente con ese documento.")
        return
    nombre = pedir("Nombre: ")
    apellidos = pedir("Apellidos: ")
    telefono = pedir("Teléfono: ")
    correo = pedir("Correo: ")
    if nombre == "" or apellidos == "":
        print("El nombre y los apellidos no pueden quedar vacíos.")
        return
    tipo = pedir("Tipo de cuenta (AHORROS/CORRIENTE): ").upper()
    if tipo not in ("AHORROS", "CORRIENTE"):
        print("Tipo de cuenta no válido.")
        return
    try:
        saldo = float(pedir("Saldo inicial: "))
    except ValueError:
        print("El saldo debe ser un número.")
        return
    if saldo < 0:
        print("El saldo no puede ser negativo.")
        return

    cur = conn.execute(
        "INSERT INTO clientes (documento, nombre, apellidos, telefono, correo) VALUES (?, ?, ?, ?, ?)",
        (doc, nombre, apellidos, telefono, correo))
    cid = cur.lastrowid
    numero = tipo[:2] + "-" + str(100000 + cid * 10)
    conn.execute("INSERT INTO cuentas (numero, tipo, saldo, cliente_id) VALUES (?, ?, ?, ?)",
                 (numero, tipo, saldo, cid))
    conn.commit()
    lista.insertar_final({"id": cid, "documento": doc, "nombre": nombre, "apellidos": apellidos,
                          "telefono": telefono, "correo": correo})
    print(f"Cliente agregado (cuenta {numero}).")


def eliminar(conn, lista):
    doc = pedir_documento()
    if doc is None:
        return
    nodo, _ = busqueda_lineal(lista, doc)
    if nodo is None:
        print("No se encontró ese cliente.")
        return
    mostrar_cliente(conn, nodo.dato)
    resp = pedir("¿Seguro que desea eliminar este cliente y sus cuentas? (s/n): ").lower()
    if resp != "s":
        print("Operación cancelada, no se eliminó nada.")
        return
    conn.execute("DELETE FROM clientes WHERE id = ?", (nodo.dato["id"],))
    conn.commit()
    lista.eliminar(nodo)
    print("Cliente eliminado de la base de datos y de la lista.")


def opcion_lineal(lista):
    doc = pedir_documento()
    if doc is None:
        return
    nodo, pasos = busqueda_lineal(lista, doc)
    if nodo is None:
        print(f"No encontrado. Pasos: {pasos} (n = {len(lista)})")
    else:
        c = nodo.dato
        print(f"Encontrado: {c['nombre']} {c['apellidos']}. Pasos: {pasos} (n = {len(lista)})")


def opcion_binaria(lista):
    doc = pedir_documento()
    if doc is None:
        return
    documentos = merge_sort([c["documento"] for c in lista.recorrer_adelante()])
    pos, pasos = busqueda_binaria(documentos, doc)
    n = len(documentos)
    print(f"Arreglo de documentos ordenado con Merge Sort (n = {n}), log2(n) = {math.log2(n):.2f}")
    if pos == -1:
        print(f"No encontrado. Pasos: {pasos}")
    else:
        print(f"Encontrado en la posición {pos}. Pasos: {pasos}")


def opcion_empirica():
    filas = comparacion_empirica([1000, 5000, 10000, 50000, 100000])
    print(f"{'n':>8} {'lineal':>8} {'binaria':>8} {'log2(n)':>8} {'floor+1':>8}")
    for n, pl, pb, lg, tope in filas:
        print(f"{n:>8} {pl:>8} {pb:>8} {lg:>8.2f} {tope:>8}")


def opcion_merge(lista):
    clientes = list(lista.recorrer_adelante())
    ordenados = merge_sort(clientes, clave=lambda c: (c["apellidos"].lower(), c["nombre"].lower()))
    exportar_csv(ordenados, RUTA_CSV, CAMPOS)
    for c in ordenados[:8]:
        print(f"  {c['apellidos']}, {c['nombre']}")
    print(f"...\nSe ordenaron {len(ordenados)} clientes y se exportó a salida/clientes_ordenados.csv")


def movimientos(conn):
    numero = pedir("Número de cuenta (ej. AH-100010): ").upper()
    cuenta = conn.execute("SELECT * FROM cuentas WHERE numero = ?", (numero,)).fetchone()
    if cuenta is None:
        print("Esa cuenta no existe.")
        return
    print(f"Saldo actual: ${cuenta['saldo']:,.0f}")
    sub = pedir("1) Depositar  2) Retirar  3) Ver historial: ")
    if sub in ("1", "2"):
        try:
            monto = float(pedir("Monto: "))
        except ValueError:
            print("El monto debe ser un número.")
            return
        if monto <= 0:
            print("El monto debe ser mayor que cero.")
            return
        if sub == "2" and monto > cuenta["saldo"]:
            print("Saldo insuficiente.")
            return
        nuevo = cuenta["saldo"] + monto if sub == "1" else cuenta["saldo"] - monto
        conn.execute("UPDATE cuentas SET saldo = ? WHERE id = ?", (nuevo, cuenta["id"]))
        conn.execute("INSERT INTO movimientos (cuenta_id, tipo, monto, fecha) VALUES (?, ?, ?, ?)",
                     (cuenta["id"], "DEPOSITO" if sub == "1" else "RETIRO", monto,
                      datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        print(f"Listo. Nuevo saldo: ${nuevo:,.0f}")
    elif sub == "3":
        filas = conn.execute("SELECT tipo, monto, fecha FROM movimientos WHERE cuenta_id = ? ORDER BY id DESC LIMIT 10",
                             (cuenta["id"],)).fetchall()
        if not filas:
            print("Esa cuenta todavía no tiene movimientos.")
        for f in filas:
            print(f"  {f['fecha']}  {f['tipo']:<9} ${f['monto']:,.0f}")
    else:
        print("Opción no válida.")


def main():
    if not os.path.exists(RUTA_BD):
        print("No existe banco.db, se crea con los datos iniciales...")
        crear_bd(RUTA_BD)
    conn = conectar()
    lista = cargar_lista(conn)
    print(f"Se cargaron {len(lista)} clientes en la lista doble.")

    while True:
        mostrar_menu()
        try:
            op = pedir("Opción: ")
        except EOFError:
            break
        if op == "0":
            print("Hasta luego.")
            break
        elif op == "1":
            if pedir("Esto borra y vuelve a crear la base de datos. ¿Continuar? (s/n): ").lower() == "s":
                conn.close()
                crear_bd(RUTA_BD)
                conn = conectar()
                lista = cargar_lista(conn)
                print(f"Base de datos creada. Clientes cargados: {len(lista)}")
            else:
                print("No se hizo ningún cambio.")
        elif op == "2":
            lista = cargar_lista(conn)
            print(f"Lista recargada con {len(lista)} clientes.")
        elif op == "3":
            recorrer(lista, True)
        elif op == "4":
            recorrer(lista, False)
        elif op == "5":
            consultar(conn, lista)
        elif op == "6":
            agregar(conn, lista)
        elif op == "7":
            eliminar(conn, lista)
        elif op == "8":
            opcion_lineal(lista)
        elif op == "9":
            opcion_binaria(lista)
        elif op == "10":
            opcion_empirica()
        elif op == "11":
            opcion_merge(lista)
        elif op == "12":
            movimientos(conn)
        else:
            print("Opción no válida.")
    conn.close()


if __name__ == "__main__":
    main()
