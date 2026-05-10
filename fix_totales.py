import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from openpyxl import load_workbook
from decimal import Decimal
from ventas.models import Venta

wb = load_workbook('Dashboard2021_50000_registros.xlsx', data_only=True)
ws = wb['BaseDeDatos']
filas = list(ws.iter_rows(values_only=True))
encabezados = filas[0]

totales = {}
for fila in filas[1:]:
    registro = dict(zip(encabezados, fila))
    folio = str(registro.get('Documento', '') or '').strip()
    ventas_val = Decimal(str(registro.get('Ventas', 0) or 0))
    if folio not in totales:
        totales[folio] = Decimal('0')
    totales[folio] += ventas_val

actualizadas = 0
for folio, total in totales.items():
    updated = Venta.objects.filter(folio=folio).update(total=total, subtotal=total)
    actualizadas += updated

print(f'Ventas actualizadas: {actualizadas}')