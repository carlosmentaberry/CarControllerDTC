# CarControllerDTC

Tabla de códigos de falla OBD2 (DTC, *Diagnostic Trouble Codes*) explicados en castellano simple: qué significa cada uno, las causas más comunes y qué revisar primero.

La usa el tablero **CarController** (una placa ESP32 con pantalla que se conecta al enchufe OBD2 del auto), pero sirve para cualquiera que quiera entender un código.

**[Ver todos los códigos](CODIGOS.md)** · **[Ver los indicadores y cómo medirlos](FICHAS.md)**

## Archivos

| Archivo | Qué es |
|---|---|
| `fallas.csv` | Los códigos de falla. Se edita a mano. |
| `fichas.csv` | Qué es cada indicador del tablero y qué se puede medir con el tester. Se edita a mano. |
| `version.txt` | Versión, entradas, bytes y MD5 de cada tabla: primero fallas, después fichas. |
| `CODIGOS.md` y `FICHAS.md` | Las mismas tablas, para leer en GitHub. |
| `actualizar_version.py` | Revisa las tablas y genera los demás. |

## Formato de fallas.csv

Un código por renglón, con siete campos separados por punto y coma:

```
codigo;marca;sistema;descripcion;que significa;causas comunes;que revisar
```

- **Marca vacía:** código genérico, vale para cualquier auto. Con marca (`FORD`, `VW`) vale solo para esa, y le gana al genérico.
- **Sin tildes ni eñes**, porque la pantalla no las tiene. Tampoco punto y coma dentro de los textos.
- **Largos:** la descripción, hasta 47 letras; el renglón entero, hasta 600.

## Formato de fichas.csv

```
titulo;que es;con el tester
```

El título no se cambia: es el que busca el programa. Valen las mismas reglas de tildes, punto y coma y largo.

## Agregar o corregir algo

1. Editar `fallas.csv` o `fichas.csv`.
2. Correr `python actualizar_version.py`. Si algo está mal, dice en qué renglón.
3. Hacer commit y push de todo.

El tablero la baja con **MENU > REGISTROS > ACTUALIZAR FALLAS**. Primero mira `version.txt` y trae cada tabla solo si cambió. GitHub puede tardar unos minutos en mostrar una versión nueva.

## Aviso

Los textos son una guía para orientarse, no un diagnóstico, y pueden tener errores. Un código dice qué midió mal la computadora, no qué pieza cambiar. Ante la duda, consultar el manual del auto o a un mecánico.
