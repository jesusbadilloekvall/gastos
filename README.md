# gastos

Herramienta en Python para convertir CSV bancarios en:

- Un Excel `resumen_gastos.xlsx`
- Un resumen en Markdown `resumen.md`

## Requisitos

- Python 3.10 (Ubuntu 22.04)
- Sin conexión a internet

## Instalación (copy/paste)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Uso (copy/paste)

```bash
gastos examples/input/banco_ejemplo_1.csv examples/input/banco_ejemplo_2.csv --output-dir examples/output
```

Al finalizar se generan:

- `examples/output/resumen_gastos.xlsx`
- `examples/output/resumen.md`

## Formato esperado del CSV

Se esperan columnas con encabezados similares a:

- Fecha: `fecha`, `fecha_operacion`, `fecha_valor`
- Descripción: `concepto`, `descripcion`, `detalle`
- Importe: `importe`, `cantidad`, `monto`

El parser admite:

- Separador `;` o `,`
- Decimales con coma o punto
- Fechas `dd/mm/yyyy`

## Tests (copy/paste)

```bash
pip install -e .[test]
pytest
```
