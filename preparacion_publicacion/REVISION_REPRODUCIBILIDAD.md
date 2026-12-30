# Triadic Scale Residuals v0.2: preparación para revisión

**Autor:** Andrés Germán García.

## Material consultado

El repositorio incluye el artículo PDF v0.2, un paquete ZIP, metadatos de cita y un manifiesto. El README presenta la relación barión-deuterio como una regularidad candidata, no como mecanismo físico establecido. Se conserva ese alcance.

## Comprobaciones realizadas

Se extrajo una copia del ZIP en un espacio de trabajo. Los 15 archivos enumerados en su manifiesto interno coincidieron con sus sumas SHA-256. El comando `python build_unified_triadic_paper.py` se ejecutó en esa copia y generó un PDF; la ejecución no demuestra que el archivo generado sea idéntico byte a byte ni que las conclusiones físicas sean correctas.

La tabla `base_comparison_v0.csv` del paquete presenta, para sus 14 observaciones y su métrica de residuo, una media de 0.272793859 en base 3 y de 0.179812715 en base 10. Son valores de ese conjunto y esa métrica; deben interpretarse junto con el texto completo y la metodología, sin afirmar una superioridad general de una base.

`preparacion_publicacion/verificar_paquete.py` comprueba, sin extracción, las sumas del manifiesto dentro del ZIP existente. Ejecutar desde la raíz: `python preparacion_publicacion/verificar_paquete.py`.

## Pendiente antes de una nueva presentación

1. Revisar las fuentes de η y D/H, unidades, incertidumbres, propagación y versiones de datos.
2. Separar el ajuste exploratorio o posterior a los datos de hipótesis fijadas con antelación; desarrollar el contraste fuera de muestra descrito en el paquete.
3. Revisar formalmente el texto, sus hipótesis y las alternativas de bases; verificar referencias originales.
4. Elegir el destino y comprobar la correspondencia entre versión del PDF, código, datos, licencia y metadatos del DOI señalado en el README.

La comprobación del manifiesto acredita coincidencia con las huellas incluidas, no autenticidad independiente ni validez científica. No se modifica ni elimina el archivo archivado.

Base consultada: commit `a93db094ec893ecb201a92d3fe035dc37343e316`; ZIP blob `34a5e2a20caf310fd5212509e46556b765dd5a67`.
