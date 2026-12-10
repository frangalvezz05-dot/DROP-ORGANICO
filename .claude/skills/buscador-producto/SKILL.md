---
name: buscador-producto
description: Busca productos ganadores y productos de ola (los que empiezan a subir) para Trebolly, en orgánico y en Meta. Navega en el Chrome de Fran con Claude in Chrome (TikTok, Instagram, Biblioteca de anuncios, Amazon.es, AliExpress, Lidl, Google Trends y Dropea), mide en qué fase de la ola está cada producto, calcula márgenes, aplica el método v2 y entrega los finalistas. Usar cuando Fran diga "busca producto", "busca productos ganadores", "productos de ola", "pasada de búsqueda", "radar de olas" o "busca para Meta".
---

# Buscador de producto y radar de olas (Trebolly)

**Método:** `trebolly/mesa-mentores-metodo-busqueda.md`. Si algo choca con él, manda el método.
**Consulta:**
- `references/fuentes.md`: cómo leer cada web, con URL y textos de pantalla.
- `references/cuentas-vigilar.md`: la competencia que hay que revisar.
- `references/campos.md`: qué va en cada campo del JSON.

**Promesa honesta:** esto sube la probabilidad de dar con un producto que venda, no lo garantiza. Ningún informe dice «ganador seguro».

## 0. Arranque (2 minutos)
1. `git pull`. Lee `memoria/estado.md` y el último informe de `trebolly/busquedas/`.
2. Esta skill solo funciona en la **sesión LOCAL** con Chrome abierto y la extensión Claude in Chrome.
   - Carga las herramientas en una sola llamada: `ToolSearch "select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__find,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__tabs_close_mcp"`. Si alguna no existe, sigue con las que salgan: lo básico es navegar y leer la página.
   - Si no aparecen o no responden, para y di a Fran: «Abre Chrome con la extensión de Claude activada y vuelve a decirme "busca producto"». No sigas sin navegador: inventarías datos.
   - Llama a `tabs_context_mcp`, abre **una pestaña nueva** y trabaja solo en ella. Si Chrome te pide permiso para una web, avisa a Fran y espera.
3. Pregunta a Fran **una sola vez**, en un mensaje:
   - carril: orgánico, Meta o los dos (por defecto, los dos);
   - familias (por defecto: habitación y luz, mascotas, frío en casa, orden de año nuevo, San Valentín, más los mundos de los socios si están en `memoria/estado.md`).

   Si no contesta en el mensaje siguiente, usa lo de por defecto. Después trabajas solo hasta el informe.
4. Si hay un archivo `trebolly/busquedas/*-nube*.json` (sin los que acaban en -evaluado; si existe `trebolly/MEGAPROMPT-100-productos.md`, sigue su plan por pasadas) con candidatos que digan «FALTAN DATOS», empieza por completarlos: es una búsqueda hecha desde la nube, sin Chrome.
5. Crea `trebolly/busquedas/AAAA-MM-DD.json` con `[]` y ve guardando cada candidato en cuanto lo tengas. Si la sesión se corta, no se pierde nada.

## 1. Reglas que no se saltan
- **Solo mirar.**
  - Ni comentar, ni seguir, ni dar «me gusta», ni guardar, ni mandar mensajes.
  - Ni comprar, ni añadir al carrito, ni rellenar formularios.
  - Ni crear cuentas ni pagar. Las cuentas son las personales de Fran.
- **Ritmo de persona:** de 5 a 10 segundos entre páginas, 90 páginas como máximo por pasada y unos 75 minutos.
  - En Instagram, 25 páginas como máximo, porque es la cuenta personal de Fran.
  - Si una web avisa de «actividad inusual», se deja esa web **del todo** hasta la pasada siguiente.
- **Vídeos ajenos:** no se descargan ni se resuben. Se copia el patrón (gancho, emoción, estructura), nunca el vídeo.
- **Bloqueos:** si aparece un captcha, «demasiadas solicitudes», una pantalla de inicio de sesión o un aviso de actividad inusual, cierra esa fuente para toda la pasada, apúntalo y sigue con las otras. **Nunca** intentes resolver ni saltar un captcha o un bloqueo.
- **Datos:**
  - un número solo entra si lo has visto en pantalla;
  - si no lo ves, el campo va vacío;
  - lo calculado o supuesto va en `notas` con [ESTIMACIÓN].
  - Nunca rellenes un hueco «por lógica».
- **Antes de investigar un producto:** `python .claude/skills/buscador-producto/evaluar.py --visto "nombre"`.
  - «YA VISTO» → sáltalo.
  - «REVISAR» → solo vuelve a medir la ola.
- **Descarta sin investigar:**
  - ropa o calzado con tallas;
  - productos frágiles (cristal) o de más de 2 kg;
  - líquidos, aerosoles o baterías grandes;
  - marcas o personajes con licencia;
  - salud y cosmética con promesas (eso incluye «adelgaza», «cura» o «quita el dolor»);
  - armas, contenido adulto, juguetes para menores de 3 años y productos para bebés.
- **Lo legal lo decide el asesor:** si dudas, apúntalo en `notas` y no opines. Si un producto lleva enchufe o pilas, pon en `notas` «eléctrico: asesor (marcado CE)».

## 2. Qué buscamos: ganadores con la ola a favor
Un producto es bueno si **pasa los filtros** (márgenes, que alguien lo venda, comentarios, demo honesta, entrega) **y la ola está a favor**. Las fases las calcula el script con lo que midas:

| Fase | Qué se ve | Qué hacemos |
|---|---|---|
| **FUERA_NO_AQUI** | Funciona en EE. UU. o Francia (3 anunciantes o más, o virales de millones) y en España lo hacen 0-2 cuentas | **La mejor:** llegar primero en español (Marc 8OqvpohPMvo) |
| **EMERGENTE** | 1-3 cuentas en España; el primer viral, hace 30 días o menos; anunciantes nuevos | Muy buena: entrar ya |
| **SUBIENDO** | 3-6 cuentas y siguen saliendo vídeos de 100.000 visitas o más | Buena: entrar con ángulo propio |
| **ESTABLE** | Demanda de todo el año, sin pico | Válida si el margen es bueno |
| **PICO** | 7 cuentas o más, 15 anunciantes o más, o copia barata a la vista | Solo con público o ángulo nuevo (`angulo_nuevo`) |
| **SATURADO** | Trends baja y sin virales recientes | Fuera |

Los umbrales de cada fase (7 cuentas, 15 anunciantes, 30 días) son una **estimación inicial** [ESTIMACIÓN]. Se ajustan con los resultados de los lanzamientos (`memoria/lecciones.md`). Una ola suele durar semanas: un viral de TikTok puede llegar al pico en un mes [DATO: guías del sector, no estudios]. Por eso, en EMERGENTE y SUBIENDO va primero el proveedor con entrega en 24-72 h (Dropea, o un almacén en la UE).

**El patrón más fuerte que tenemos** [DATO, `trebolly/analisis-perfiles-instagram.md`]: las cuentas ganadoras son **nuevas (1-2 meses), de un solo producto** y publican 1-4 reels al día. Tienen una mediana de 30.000-170.000 visitas y máximos de millones. **Encontrar cuentas así es encontrar una ola.**

## 3. La pasada
### A. Radar de olas (sobre la mitad del tiempo)
1. **Cuentas a vigilar** (`references/cuentas-vigilar.md`): en cada una, mira los 6 últimos vídeos. ¿Ha cambiado de producto o sacado uno nuevo? Eso es un candidato.
2. **Cazar cuentas nuevas de un solo producto:** en TikTok e Instagram (búsquedas de `references/fuentes.md`), quédate con las cuentas que cumplan todo esto:
   - el primer vídeo es de hace 90 días o menos;
   - tienen 150 publicaciones o menos;
   - la mediana de sus 12 últimos vídeos es de 30.000 visitas o más;
   - el enlace va a una tienda de un solo producto.

   Su producto es candidato. Apunta el país de la cuenta.
3. **Biblioteca de anuncios, anuncios nuevos:**
   - En EE. UU. y Francia: anuncios que empezaron en los últimos 14 días, con varios anunciantes distintos para el mismo producto → `anunciantes_fuera`.
   - Después busca ese producto en España → `anunciantes_es` y `anunciantes_es_nuevos_14d`.
4. **Amazon.es, «Productos de mayor movimiento»** en las categorías de las familias. Lo que sube y no es de marca es candidato. Si aparece ahí → `amazon_movers` = si.
5. **Google Trends, 3 meses, España:** en «Consultas relacionadas», pestaña «En aumento». Los términos de producto que suben son candidatos.

Objetivo: **25-40 candidatos** en unas 35 páginas.
- Si a los 45 minutos tienes menos de 15, amplía a otras familias. No relajes los filtros.
- **Cribado rápido antes del paso B**, sin abrir más páginas:
  - quita los repetidos (`--visto`), los excluidos de la regla 1 y los que no pueden dar margen (coste visto o estimado por encima de 8 € en orgánico o de 23 € en Meta);
  - de los que queden, sigue solo con los **15 de ola más clara**.

**Presupuesto de páginas:** radar unas 35, completar unas 45 (15 × 3) y verificar 10. Total, 90.

### B. Completar cada candidato (3-4 páginas por producto como máximo)
6. **Medir la ola:** busca el producto en TikTok y en Instagram (España).
   - `cuentas_es_30d` = cuentas distintas en España que lo han publicado en 30 días. Cuéntalas entre los 30 primeros resultados de la búsqueda en TikTok, más los de Instagram.
   - `videos_100k_14d` = vídeos de 100.000 visitas o más en 14 días.
   - `dias_desde_primer_viral_es`.
   - `trends`: sube, plano o baja.
   - `copia_barata` = si, si en los comentarios o en Lidl o Temu aparece el mismo artículo muy barato.
7. **Coste:**
   - Dropea primero (catálogo, con la sesión de Fran) → `coste`, `proveedor`=Dropea, `dias_envio`=2.
   - Si no está, AliExpress → `proveedor`=AliExpress, con nota [ESTIMACIÓN] (el script suma el envío y la aduana).
8. **Precio de referencia:** el MISMO artículo más barato en Amazon.es o Lidl → `precio_amazon_lidl` (vacío si no está).
9. **Nuestro precio:** en orgánico 29,90 o 34,90 €; en Meta 59,90, 69,90 o 79,90 €. Elige el más bajo que deje margen. El script te da `coste_max_organico` y `coste_max_meta` para comprobarlo.
10. **Prueba de comentarios** (orgánico): 50 primeros comentarios del vídeo viral → `com_donde` y `com_mas_barato`.
11. **Filtros manuales** (si/no):
    - O2, O4, O5, O6 (orgánico) y M3, M4, M5, M6 (Meta), según `references/campos.md`;
    - `demo` = «IA» si se enseña con ambiente o emoción; «muestra» si es de antes y después;
    - `senales` (0-4);
    - `angulo_nuevo` (público o uso que nadie trabaja, Marc 8eo_7E1fiSA);
    - `gancho_viral`: el texto o la acción de los 3 primeros segundos del viral, para copiar el patrón y no el vídeo;
    - `enlaces` (vídeo, cuenta, anuncio, Amazon, proveedor).

### C. Evaluar
12. `python .claude/skills/buscador-producto/evaluar.py trebolly/busquedas/AAAA-MM-DD.json`
    - En Windows, si no existe `python`: `C:\Users\frangalveez\.graphify-venv\Scripts\python.exe`.
    - La primera vez de cada sesión, ejecuta antes `--prueba`: tiene que decir «TODO BIEN».
13. **Segunda vuelta** (una sola): completa los 5 primeros que salgan como «FALTAN DATOS» (20 páginas como máximo) y vuelve a evaluar.
14. **Verificar a los finalistas:** vuelve a abrir el vídeo viral y el anuncio o la tienda de los 3 primeros. Confirma visitas, fecha y precio. Si algo no cuadra, corrige el JSON y vuelve a evaluar. **No se informa de nada sin verificar.**

## 4. El informe para Fran (en el chat, corto y claro)
1. **Una línea:** cuántos candidatos, cuántos finalistas y qué fuentes fallaron.
2. **Los 3 mejores finalistas**, ordenados por nota. De cada uno:
   - **qué es** y **fase de la ola**, con el porqué en una línea;
   - **números:** precio, coste, margen del suelto y margen medio con packs (o el de Meta);
   - **pruebas:** enlaces al vídeo viral, a la cuenta o anuncio y a Amazon o Lidl [DATO];
   - **ángulo:** el público nuevo y 3 ganchos (emoción primero y una persona en los 3 primeros segundos, Marc YOgCnLtNgHE);
   - **demo:** con IA o con muestra (Dropea, 24-48 h).
3. **Recomendación:** cuál lanzar el lunes en orgánico y si alguno sirve para Meta en enero.
4. **Si no hay finalistas:** dilo claro, di qué filtro tumbó a más productos (sale en el informe) y propone otras familias. **No bajes los filtros:** eso lo deciden los socios.

## 5. Al acabar
- Cierra las pestañas que abriste.
- Añade una línea a `memoria/estado.md`: fecha, candidatos, finalistas y siguiente paso.
- Si una fuente cambió (otra URL, un botón nuevo, un bloqueo), apúntalo en `memoria/lecciones.md` y corrige `references/fuentes.md`.
- Commit y push a la rama de trabajo.

## 6. Si algo falla
| Problema | Qué hacer |
|---|---|
| La extensión no responde (2-3 intentos) | Para y avisa a Fran; no sigas a ciegas |
| Captcha, inicio de sesión o bloqueo | Cierra esa fuente para toda la pasada y sigue con las demás |
| TikTok no enseña las visitas en la búsqueda | Ábrelas en el perfil de la cuenta (cada vídeo enseña sus visitas) |
| La Biblioteca no deja filtrar por fecha en la URL | Usa el filtro de la pantalla y copia la URL resultante en `references/fuentes.md` |
| Dropea pide iniciar sesión | Pide a Fran que la abra; mientras tanto, usa AliExpress con [ESTIMACIÓN] |
| El script falla | Ejecuta `--prueba`; si falla, para y avisa: no calcules márgenes a mano |

## 7. Que se haga sola
- **En la app de escritorio de Claude:** tarea programada semanal (por ejemplo, el domingo por la mañana) con el texto «busca producto, carril los dos, familias por defecto», en la carpeta del proyecto [NO SEGURO: depende de la versión de la app].
- **Lo que hace falta:** el ordenador encendido y Chrome abierto con la extensión.
- **El lunes:** los socios solo leen el informe y deciden.
