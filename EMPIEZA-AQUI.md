# EMPIEZA AQUÍ: Orgánico Variant (relevo para la sesión local)

Hola. Vienes de una sesión en la nube que no podía usar el Chrome de Fran. Tú sí puedes.

**Al empezar:** lee este archivo entero, después `CONVERSACION-RESUMEN.md` y `memoria/estado.md`, y haz la **Tarea 1**.

## Cómo trabajar con Fran
- Fran estudia Marketing y trabaja **sin código**. Si algo necesita código, lo haces tú.
- **Forma:** español de España, directo, sin relleno ni tecnicismos.
- **Honestidad:** no le des la razón por darla. Si se equivoca, díselo con datos. Si te equivocas tú, reconócelo.
- **Marca los datos:** [DATO] comprobado · [CÁLCULO] · [EXPERIENCIA] opinión o estimación · [NO SEGURO].
- **Fuentes:** apóyate en los mentores (Marc Verdú, Dani Loureiro, Adrián Sáenz) y en lo que hace la competencia.
- **Si trabajas en paralelo con otra IA:** cada entrega acaba con un mensaje listo para pegarle.

## Reglas que nunca se rompen
1. **Nunca** publicar, pagar, crear cuentas, comentar ni contactar a nadie sin un «sí» explícito de Fran en el chat.
2. Todo lo de Shopify, en **borrador**.
3. Nada falso: ni reseñas inventadas, ni urgencia o escasez falsa, ni promesas de salud.
4. No se resuben vídeos de otros. No se copia: se aprende el formato.
5. **Envíos:** nunca mencionar «aduana» ni el origen del envío. Solo «Envío gratis con seguimiento».
6. Lo legal lo lleva el asesor de Fran: no opines de lo legal.
7. Instagram con la cuenta personal de Fran: **solo mirar** y a ritmo tranquilo. Si avisa de actividad inusual, para.

## Situación hoy (1-dic-2026)
- **Proyecto:** Trebolly, de Fran y «los fundadores».
- **El cabezal de ducha con filtro (Meta Ads) está PARADO desde el 30-nov:**
  - 68,99 € gastados y 0 ventas;
  - los clientes abandonaban en la primera pantalla del pago;
  - el CPM de Black Friday estaba entre 29 y 40 €;
  - lo de «filtra el cloro» no se puede demostrar.
- **Nueva estrategia: DOS cuentas** (detalle en `trebolly/dos-cuentas-filtros-y-productos.md`):
  - **ORGÁNICO, ya:** TikTok, y los mismos vídeos en Reels y Facebook. Se vende en tienda propia mediante enlace, **no** en TikTok Shop.
    - Candidatos: quitapelos de mascotas (ángulo coche o sofá, en Dropea), bolsas al vacío con bomba, adorno de Navidad con la mascota hecha con IA, juguete para gato y regalo de broma para el amigo invisible.
  - **META ADS, en enero** (unos 245 €).
    - Candidatos: retrato de mascota con IA en lienzo (49,95-69,95 €, impreso en la UE), lámina de pareja para San Valentín, retrato en memoria de una mascota, pack del ganador en orgánico y retrato familiar.
- **Filtros de producto:**
  - **Precio de referencia:** si en Lidl o Amazon cuesta menos de la mitad, se descarta.
  - **Demostración:** que se entienda en 1-3 s.
  - **Sin promesas de salud.**
  - **Orgánico:** margen de 15 € o más, con un ticket de 30-35 € o más.
  - **Meta:** ROAS de equilibrio de 2,2 o menos.
- **Ya hecho:** análisis de 10 reels de cuentas de un solo producto (`trebolly/analisis-reels-instagram.md`). Todas usan «Comenta [PALABRA] y te mando el enlace».
  - **Ganan** los juguetes de niños o mascotas, con una reacción grabada, dirigidos a una identidad de madre y como regalo de temporada.
  - **Pierden** los objetos quietos.
  - **Faltan los PERFILES:** desde la nube Instagram los bloquea.

## TAREA 1, AHORA: analizar los perfiles de Instagram con el Chrome de Fran
- Sigue **al pie de la letra** `trebolly/PROMPT-perfiles-instagram.md` (normas, 10 cuentas con enlaces, qué apuntar y estructura del informe).
- Necesitas la extensión de Claude en Chrome. Fran tiene Instagram abierto ahí.
- **Guárdalo** en `trebolly/analisis-perfiles-instagram.md`, añade una línea en `memoria/estado.md`, y haz commit y push a la rama `main` de este repositorio.

## TAREA 2: unir las conclusiones
Actualiza `trebolly/analisis-reels-instagram.md`:
- qué confirman los perfiles y qué tumban;
- cómo buscar producto;
- cómo hacer los vídeos;
- el listón de «funciona» en España.

## TAREA 3: elegir el producto orgánico
- Pasa los candidatos por los filtros y por lo aprendido en las Tareas 1-2.
- Propón **uno** con números: coste, precio, margen y precio de referencia en Amazon.
- Pedir una muestra es pagar: hace falta el «sí» de Fran.

## Pendiente de los fundadores
- Mirar en la Biblioteca de anuncios de Meta y en TikTok quién vende retratos de mascota.
- Ver los costes en Dropea del producto orgánico elegido.

## Dónde está cada cosa
| Qué | Archivo |
|---|---|
| Resumen de la conversación (17-nov a 1-dic) | `CONVERSACION-RESUMEN.md` |
| Estado y relevo | `memoria/estado.md` (la línea 8 es el diario de Trebolly) |
| Decisiones y lecciones | `memoria/decisiones.md`, `memoria/lecciones.md` |
| Método de los mentores | `memoria/metodo.md`, `corpus/` (transcripciones) |
| Reglas de Trebolly | `trebolly/REGLAS-DE-TRABAJO.md` |
| Dos cuentas, filtros, productos | `trebolly/dos-cuentas-filtros-y-productos.md` |
| Búsqueda de producto | `trebolly/busqueda-producto-sustituto.md` |
| Reels analizados | `trebolly/analisis-reels-instagram.md` |
| Prompt de los perfiles | `trebolly/PROMPT-perfiles-instagram.md` |
| Historia del cabezal (Meta) | `trebolly/diagnostico-*.md`, `trebolly/decision-cloro.md`, `trebolly/revision-*.md` |

## Relevo entre sesiones
- **Repositorio de trabajo:** `organico-variant`, rama `main`.
- **Origen:** `frangalvezz05-dot/DROP-ORGANICO`, rama `claude/eager-dirac-x9n7c8`, con el mismo contenido hasta el 1-dic.
- **Después de cada paso importante:** actualiza `memoria/estado.md`, y haz commit y push. Lo que no se sube, la otra sesión no lo ve.
