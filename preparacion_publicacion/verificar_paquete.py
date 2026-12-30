"""Verifica los archivos del manifiesto dentro de la copia ZIP, sin extraerla."""
import hashlib
from pathlib import Path
from zipfile import ZipFile

paquete = Path('paper_unified_triadic_scale_residuals_package_v0_2.zip')
with ZipFile(paquete) as z:
    lineas = z.read('file_checksums_sha256.tsv').decode('utf-8').splitlines()
    diferencias = []
    for linea in lineas:
        esperado, nombre = linea.split('\t', 1)
        try:
            obtenido = hashlib.sha256(z.read(nombre)).hexdigest()
        except KeyError:
            diferencias.append((nombre, 'ausente'))
            continue
        if obtenido != esperado:
            diferencias.append((nombre, 'contenido distinto'))
    if diferencias:
        raise SystemExit(f'No coincide: {diferencias}')
    print(f'Verificados {len(lineas)} archivos del manifiesto.')
