---
name: buscador-producto
description: Busca productos ganadores para Trebolly (orgánico y Meta) navegando en el Chrome de Fran con Claude in Chrome (TikTok, Instagram, Biblioteca de anuncios de Meta, Amazon.es, AliExpress, Lidl, Google Trends y Dropea), aplica el método v2, calcula márgenes y deja un informe con los finalistas. Usar cuando Fran diga "busca producto", "busca productos ganadores", "/buscador-producto", "pasada de búsqueda" o "busca para Meta".
---

# Buscador de producto (método v2, casi automático)

Fuente del método: `trebolly/mesa-mentores-metodo-busqueda.md`. Si algo de aquí lo contradice, manda ese documento.

## 0. Antes de empezar (1 minuto)
1. `git pull` de la rama de trabajo. Lee `memoria/estado.md` y la última búsqueda en `trebolly/busquedas/` (para no repetir productos).
2. Esto **solo funciona en la sesión LOCAL** (el ordenador de Fran), con la extensión Claude in Chrome activa.
   - Si existe la skill `chrome-browser`, léela antes del primer paso.
   - Si no tienes las herramientas `mcp__claude-in-chrome__*`, búscalas con ToolSearch. Si no aparecen, para y dile a Fran: «Abre Chrome con la extensión de Claude y vuelve a decirme "busca producto"».
3. Pregunta a Fran **una sola vez** (si no lo ha dicho ya):
   - carril: orgánico, Meta o los dos (por defecto, los dos);
   - familias o mundos (por defecto: habitación y luz, mascotas, frío en casa, orden de año nuevo, San Valentín, y los mundos de los socios si están en `memoria/estado.md`).
   Después trabaja solo hasta el informe, sin volver a preguntar.

## 1. Reglas que no se saltan nunca
- **Solo mirar.** No comentar, no seguir, no dar «me gusta», no mandar mensajes, no comprar, no añadir al carrito, no rellenar formularios. Tampoco crear cuentas ni pagar nada.
- **Ritmo humano:** 4-8 segundos entre páginas y 60 páginas como máximo por pasada. Trabaja en una pestaña nueva y ciérrala al acabar.
- **Captcha, «demasiadas peticiones» o pantalla de inicio de sesión:** deja esa fuente, apúntalo en el informe y sigue con las otras. Nunca intentes saltar un captcha ni un bloqueo.
- **Dropea:** solo leer el catálogo con la sesión que Fran ya tiene abierta.
- **Datos:** apunta solo lo que ves en pantalla. Lo que no ves va vacío, no lo estimes. Las estimaciones van en «notas» con [ESTIMACIÓN].
- **Nada de productos de marca registrada, salud, armas, adultos ni copias.**

## 2. La pasada (en este orden)
Objetivo: **25-40 candidatos** en `trebolly/busquedas/AAAA-MM-DD.csv`, copiando la cabecera de `trebolly/plantilla-embudo-producto.csv`.

**A. Descubrir (lo que YA se vende)**
1. **TikTok:** `https://www.tiktok.com/search/video?q=BUSQUEDA`
   - Busca en español («cosas de amazon», «producto viral», «me lo compré por tiktok», «regalo original», «para mi gato», «para mi perro», «habitación aesthetic», «san valentín regalo», «orden casa») y en inglés («tiktok made me buy it», «amazon finds», «product for cat», «room decor»).
   - De cada vídeo de producto reciente: abre el perfil de la cuenta.
     - ¿Tiene tienda o enlace en la biografía? → `vendedor`.
     - Visitas de ese vídeo → `visitas_o_dias`.
   - Solo entran vídeos de los últimos 30 días con 100.000 visitas o más.
2. **Instagram:** `https://www.instagram.com/explore/search/keyword/?q=BUSQUEDA`. Lo mismo, con reels. Si pide iniciar sesión y Fran no la tiene abierta, sáltalo.
3. **Biblioteca de anuncios de Meta:** `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ES&q=BUSQUEDA&search_type=keyword_unordered&media_type=all`
   - Búsquedas: «envío gratis», «2x1», «pago contra reembolso», más la familia. Repite con `country=US` y «free shipping».
   - Apunta: fecha «En circulación desde» (días → `visitas_o_dias`), «X anuncios usan este contenido» (→ `versiones_anuncio`) y cuántos anunciantes distintos venden lo mismo.
4. **Amazon.es:** `https://www.amazon.es/gp/movers-and-shakers/` y `https://www.amazon.es/gp/bestsellers/` en hogar, mascotas, iluminación y deportes. Sirve como fuente de ideas y como precio de referencia.

**B. Completar cada candidato (2-3 páginas por producto como máximo)**
5. **Coste:**
   - Dropea primero (busca el producto en el catálogo) → `coste`, `proveedor`=Dropea, `dias_envio`=2.
   - Si no está: AliExpress `https://www.aliexpress.com/wholesale?SearchText=BUSQUEDA&SortType=total_tranpro_desc` → `coste` y `proveedor`=CJ/AliExpress, con nota [ESTIMACIÓN: el coste de CJ puede variar].
6. **Precio de referencia:**
   - Amazon.es `https://www.amazon.es/s?k=BUSQUEDA` y Lidl `https://www.lidl.es/q/search?q=BUSQUEDA`.
   - Apunta el precio del MISMO artículo más barato → `precio_amazon_lidl` (vacío si no está).
7. **Nuestro precio** (`precio_nuestro`): el suelto en orgánico es 29,90 o 34,90; en Meta, 59,90, 69,90 o 79,90. Elige el que deje margen sin ser más del doble del de Amazon.
8. **Prueba de comentarios** (solo candidatos de orgánico que hayan pasado el paso 1): en el vídeo viral, lee los 50 primeros comentarios.
   - `com_donde` = cuántos preguntan «dónde lo compro» o piden el enlace.
   - `com_mas_barato` = cuántos dicen «en Amazon / Temu / Lidl está a X».
9. **El resto de filtros** (si/no):
   - O2: alguien lo vende con un vídeo de 100.000 visitas o más en 30 días.
   - O4: la demo es honesta con IA, porque es de ambiente o emoción (si es de antes y después, pon «no» y en notas «muestra»).
   - O5: se vende en las próximas 6 semanas (míralo en Google Trends: `https://trends.google.es/trends/explore?geo=ES&q=BUSQUEDA`).
   - O6: entrega en 72 h o menos, o hasta 9 días.
   - M3: 3 anunciantes o más, uno con anuncios desde hace 30 días o más y 4 versiones o más.
   - M4: hay un gancho probado.
   - M5: sin promesas de salud y con muestra en 2-3 días.
   - M6: fechas desde el 8-10 de enero.
   - `senales` (0-4): viral de una cuenta que vende; anuncio de 30 días o más; 3 vendedores o más; funciona fuera y nadie lo hace en español.

**C. Evaluar (automático)**
10. Ejecuta: `python .claude/skills/buscador-producto/evaluar.py trebolly/busquedas/AAAA-MM-DD.csv`
    - Si `python` no existe en Windows, usa `C:\Users\frangalveez\.graphify-venv\Scripts\python.exe`.
    - El script calcula los márgenes (suelto, packs y media), O1, M1, O3 y M2, y da el veredicto: FINALISTA, FALTAN DATOS o NO PASA. Después ordena.
11. **Segunda vuelta** (una sola): a los 5 primeros con «FALTAN DATOS» complétales lo que falte (máximo 15 páginas más) y vuelve a ejecutar el script.

## 3. El informe para Fran (en el chat, corto)
- **Arriba:** los 3 mejores FINALISTAS. De cada uno:
  - enlaces (vídeo, cuenta que lo vende, anuncio, Amazon, proveedor);
  - márgenes;
  - un ángulo con público nuevo (qué cambiar respecto a quien lo vende);
  - 3 ganchos;
  - IA o muestra.
- **Debajo:** cuántos candidatos se miraron y qué fuentes fallaron (captcha, inicio de sesión).
- **Recomendación:** cuál lanzar el lunes en orgánico y si alguno vale para Meta en enero. Marca [DATO] lo visto y [ESTIMACIÓN] lo calculado.
- **Si no hay ningún finalista:** dilo claro, di qué filtro tumbó a más productos y propone la siguiente pasada (otras familias). No bajes los filtros por tu cuenta.

## 4. Al acabar
- Añade una línea a `memoria/estado.md` (fecha, nº de candidatos, finalistas, siguiente paso).
- Si aprendiste algo de las fuentes (una URL que ya no va, un bloqueo), apúntalo en `memoria/lecciones.md`.
- `git add` + commit + push a la rama de trabajo.

## Automatizar
Para que se haga sola cada día: en la app de escritorio de Claude, Fran puede crear una tarea programada que diga «busca producto, carril los dos, familias por defecto», en la carpeta TIENDA DROPSHIPPING [NO SEGURO: depende de su versión de la app]. Chrome tiene que estar abierto con la extensión.
