# Ficha de cerdas · La Lucía

Página pública de solo lectura que se abre al escanear el QR de la caravana de cada cerda.

- `index.html`: la ficha. Lee la cerda de `?id=<CARAVANA>` (o de `#<CARAVANA>`) y carga `data/<CARAVANA>.json`.
- `data/`: un archivo JSON por cerda. n8n lo actualiza cada vez que llega un formulario de Kobo.
- `generar_json.py`: script de la carga inicial, que arma los JSON desde el Excel exportado de las listas de SharePoint.

URL del QR: `https://jfonseca04.github.io/ficha-cerdas/?id=<CARAVANA>`

## Formato del JSON por cerda

```json
{"caravana":"Z9798","genetica":"337","paridad":2,"ubicacion":"N1-4-8","sala":"N1","estado":"Activa",
 "ultima_etapa":"Preparto","fecha_ultima_etapa":"2026-06-15","ultima_cc":16,"fecha_ultima_cc":"2026-06-15",
 "baja":null,"motivo_baja":null,"actualizado":"2026-12-08",
 "partos":[{"n":2,"fecha":"2026-06-15","ubic":"N1-4-8","nt":15,"nv":15,"nm":0,"mo":0,"peso":null,"cc":16,
            "ind":"No","asist":"No","obs":null,"destete":null,"cc_dest":15,"pts":1,"alerta":"OK",
            "descarte":null,"motivo":null,"obs_dest":null}],
 "cc":[{"fecha":"2026-06-15","etapa":"Preparto","cc":16,"paridad":2}]}
```
