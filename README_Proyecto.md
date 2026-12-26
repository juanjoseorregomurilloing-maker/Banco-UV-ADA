# Banco UV - Proyecto Final ADA

Banco educativo hecho en Python 3 con SQLite y una lista doblemente enlazada de clientes.
Incluye búsqueda lineal y binaria con conteo de pasos, Merge Sort propio con exportación a CSV
y un menú de consola. No necesita instalar librerías: solo usa la biblioteca estándar de Python
(sqlite3, csv, math, datetime).

## Requisitos

- Python 3.8 o superior.
- Para revisar que lo tienes, abre una terminal y escribe `python --version`
  (en Mac normalmente es `python3 --version`).

## Cómo ejecutarlo

**Windows**

1. Descomprime la carpeta `proyecto_banco_uv`.
2. Abre el símbolo del sistema (cmd) dentro de esa carpeta. Una forma rápida: entra a la carpeta
   en el explorador, escribe `cmd` en la barra de direcciones y presiona Enter.
3. Ejecuta:

   ```
   python main.py
   ```

**Mac**

1. Descomprime la carpeta `proyecto_banco_uv`.
2. Abre la Terminal y entra a la carpeta, por ejemplo: `cd ~/Downloads/proyecto_banco_uv`
3. Ejecuta:

   ```
   python3 main.py
   ```

Si `banco.db` no existe, el programa la crea solo con 60 clientes y sus cuentas (seed 42, así
siempre salen los mismos datos). También se puede generar aparte con:

```
python db/crear_bd.py
```

(o la opción 1 del menú, que pide confirmación antes de borrar y volver a crear).

## Menú

| Opción | Qué hace |
|---|---|
| 1 | Crea / regenera la base de datos con los datos iniciales (pide s/n) |
| 2 | Recarga los clientes de la BD a la lista doble |
| 3 | Recorre la lista adelante (cabeza -> cola) |
| 4 | Recorre la lista atrás (cola -> cabeza) |
| 5 | Consulta un cliente por documento: datos y saldos de sus cuentas |
| 6 | Agrega un cliente con su cuenta (BD y lista) |
| 7 | Elimina un cliente; pide confirmación s/n y solo borra si la respuesta es "s" |
| 8 | Búsqueda lineal sobre la lista doble por documento, con pasos |
| 9 | Búsqueda binaria sobre el arreglo de documentos ordenado con Merge Sort, con pasos |
| 10 | Compara pasos medidos contra n y contra log2(n) |
| 11 | Ordena los clientes por apellidos y nombre con Merge Sort y exporta `salida/clientes_ordenados.csv` |
| 12 | Depósito, retiro e historial de movimientos de una cuenta (opcional del enunciado) |
| 0 | Salir |

## Estructura de carpetas

```
proyecto_banco_uv/
  README.md
  main.py              menú principal
  lista_doble.py       nodos y operaciones de la lista doble
  busquedas.py         búsqueda lineal y binaria, comparación empírica
  merge_sort.py        Merge Sort propio y exportación a CSV
  banco.db             base de datos SQLite ya generada
  db/crear_bd.py       esquema y datos iniciales
  salida/clientes_ordenados.csv
  salida/sesion_consola.txt   salida de consola de una ejecución de prueba
  informe.docx         informe del proyecto
```

## Notas

- El Merge Sort está implementado a mano; en ningún lado se usa `sorted()` ni `list.sort()`.
- Para probar rápido, un documento que existe con los datos iniciales es `1383158606`
  y una cuenta de ejemplo es `AH-100040`.
- Si se quiere volver a los datos de origen después de hacer pruebas, usar la opción 1 del menú.
