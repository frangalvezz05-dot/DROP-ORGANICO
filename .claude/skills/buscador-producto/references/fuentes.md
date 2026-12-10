# Fuentes: cómo leer cada web (comprobado el 10-dic-2026; puede cambiar)
Regla: si la pantalla no coincide con lo que dice aquí, manda la pantalla. Corrige este archivo al acabar.

## TikTok
- **Búsqueda de vídeos:** `https://www.tiktok.com/search/video?q=BUSQUEDA`.
  - Los filtros de fecha y orden cambian según el país y la búsqueda [DATO: fuentes de terceros, no oficiales]. Si hay «Fecha de publicación», usa el periodo más corto que llegue a 30 días.
  - Algunas tarjetas de la búsqueda enseñan los «me gusta», no las visitas. Las visitas se ven en la cuadrícula del perfil.
- **Perfil:** `https://www.tiktok.com/@CUENTA`. Mira:
  - las visitas de cada vídeo en la cuadrícula;
  - el enlace de la biografía;
  - la fecha del primer vídeo (baja hasta el final, o abre el más antiguo).
  - Mediana = la cifra del medio de los 12 últimos.
- **Búsquedas en español:** cosas de amazon, producto viral, me lo compré por tiktok, regalo original, para mi gato, para mi perro, habitación aesthetic, regalo san valentín, orden casa, invierno casa, gadget cocina.
- **Búsquedas en inglés:** tiktok made me buy it, amazon finds, product for cat, dog gadget, room decor, winter gadget, valentines gift.
- **TikTok Creative Center, «Top products»:** `https://ads.tiktok.com/business/creativecenter/top-products/pc/en`, con región España. Una guía de 2026 dice que esa página puede redirigir a la portada [NO SEGURO]. Si redirige, sáltala.

## Instagram
- **Búsqueda:** `https://www.instagram.com/explore/search/keyword/?q=BUSQUEDA`. Necesita la sesión de Fran: solo mirar.
- **En el perfil (pestaña Reels):** las visitas de cada reel, el enlace de la biografía y el número de publicaciones.
- Las «cuentas similares» enseñan contactos personales: no sirven [DATO, lecciones 1-dic].

## Biblioteca de anuncios de Meta
- **URL base:** `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ES&q=BUSQUEDA&search_type=keyword_unordered&media_type=all`
  - Cambia `country=` a `US` o `FR` para mirar fuera.
  - Filtro de fecha: ponlo en la pantalla (Filtros → fechas de impresión o de inicio) y copia la URL. Herramientas de terceros usan parámetros como `start_date[min]=AAAA-MM-DD` [NO SEGURO: no es documentación oficial].
- **Qué leer de cada anuncio:**
  - la fecha de inicio («En circulación desde…»);
  - si hay varios anuncios con el mismo contenido («X anuncios usan este contenido…»);
  - el nombre de la página anunciante;
  - el enlace a la tienda.
  - Los textos exactos de la pantalla pueden variar: lee lo que salga.
- **Anuncios dirigidos a la UE:** Meta enseña las fechas, la segmentación y a quién se mostró [DATO: Meta, ago-2023, por la DSA]. Si la ficha del anuncio da una cifra de alcance en la UE, apúntala en `notas`: un alcance alto en pocos días es señal de que alguien lo escala [ESTIMACIÓN].
- **Búsquedas en España:** envío gratis, 2x1, 50 %, pago contra reembolso (sale mucho dropshipping español), más la familia.
- **Búsquedas en EE. UU.:** free shipping, 50% off, más la familia.

## Amazon.es
- **Productos de mayor movimiento:** `https://www.amazon.es/gp/movers-and-shakers/` (elige la categoría en el menú de la izquierda). Son los que más han subido en ventas en 24 h [DATO: guías de terceros].
- **Los más vendidos:** `https://www.amazon.es/gp/bestsellers/`.
- **Buscar un precio:** `https://www.amazon.es/s?k=BUSQUEDA`. Apunta el precio del MISMO artículo, no de uno parecido.
- **Bloqueos:** desde servidores en la nube sale un control de robots [DATO, 10-dic]. Desde el Chrome de Fran debería funcionar. Si sale el control, sáltalo.

## AliExpress, Lidl y Temu
- **AliExpress:** `https://www.aliexpress.com/wholesale?SearchText=BUSQUEDA&SortType=total_tranpro_desc` (ordenado por pedidos). Es un coste orientativo: [ESTIMACIÓN].
- **Lidl:** `https://www.lidl.es/q/search?q=BUSQUEDA`.
- **Temu:** solo para ver si hay copia barata, no como proveedor.

## Google Trends
- **URL:** `https://trends.google.es/trends/explore?geo=ES&date=today%203-m&q=BUSQUEDA`.
  - `trends` = sube, plano o baja, comparando el último mes con los dos anteriores.
  - En «Consultas relacionadas», la pestaña «En aumento» saca términos que acaban de despegar.

## Dropea
- Proveedor de España y Portugal con entrega en 24-48 h, según opiniones de usuarios en su ficha de la Shopify App Store [DATO: apps.shopify.com/dropea]. Se presenta como dropshipping contra reembolso.
- Busca en su catálogo con la sesión de Fran y apunta el coste del producto. Los costes de preparación y envío están en `config.json` (fórmula de los socios).
