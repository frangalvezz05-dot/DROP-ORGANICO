# Campos del JSON de una búsqueda
El archivo es una lista: `[ {candidato}, {candidato} ]`. Los números van sin €, con punto o coma. Si no lo has visto, déjalo vacío o no lo pongas.

| Campo | Qué es |
|---|---|
| producto | Nombre corto y genérico (sin marca) |
| carril | organico o meta |
| familia | Habitación y luz, mascotas, etc. |
| fuente | radar-cuenta, radar-nueva, biblioteca, amazon-movers, trends o tiktok |
| enlaces | Lista de URL: vídeo, cuenta, anuncio, Amazon, proveedor |
| precio_nuestro | 29.90 / 34.90 (orgánico) · 59.90 / 69.90 / 79.90 (Meta) |
| coste | Coste del producto en el proveedor |
| proveedor | Dropea, BigBuy, CJ o AliExpress (CJ y AliExpress suman envío y aduana) |
| dias_envio | Días hasta el cliente |
| precio_amazon_lidl | El mismo artículo más barato en Amazon.es o Lidl (vacío = no está) |
| com_donde / com_mas_barato | Recuento de la prueba de comentarios (50 primeros) |
| cuentas_es_30d | Cuentas distintas en España que lo han publicado en 30 días |
| videos_100k_14d | Vídeos de 100.000 visitas o más en 14 días (España) |
| dias_desde_primer_viral_es | Días desde el primer vídeo de 100.000 visitas o más en España |
| anunciantes_es / anunciantes_es_nuevos_14d | Anunciantes activos en España / con anuncios empezados en 14 días |
| anunciantes_fuera | Anunciantes en EE. UU. o Francia con 30 días o más de anuncios |
| trends | sube, plano o baja (3 meses, España) |
| amazon_movers | si, si sale en «Productos de mayor movimiento» |
| copia_barata | si, si se ve el mismo artículo muy barato (Lidl, Temu o comentarios) |
| O2 | si: una cuenta con tienda lo vende con un vídeo de 100.000 visitas o más en 30 días |
| O4 | si: la demo es honesta (con IA si es ambiente o emoción; si es de antes y después, solo con muestra) |
| O5 | si: se vende en las próximas 6 semanas |
| O6 | si: entrega en 72 h o menos, o hasta 9 días con fechas reales |
| M3 | si: 3 anunciantes o más, uno con anuncios de 30 días o más y 4 versiones o más |
| M4 | si: hay un gancho probado (nuestro orgánico o el que se repite en los anuncios largos) |
| M5 | si: sin promesas de salud y con muestra en 2-3 días |
| M6 | si: lanzamiento desde el 8-10 de enero |
| demo | IA o muestra |
| senales | 0-4: viral de una cuenta que vende · anuncio de 30 días o más · 3 vendedores o más · funciona fuera y nadie lo hace en español |
| gancho_viral | Texto o acción de los 3 primeros segundos del viral (para copiar el patrón, no el vídeo) |
| angulo_nuevo | Público o uso que nadie trabaja (obligatorio si la ola está en PICO) |
| notas | Lo que no ha cabido; las estimaciones, con [ESTIMACIÓN] |

**Los calcula el script (no los rellenes):** O1, O3, O7, M1, M2, M7, márgenes, fase de la ola, nota y veredicto.
