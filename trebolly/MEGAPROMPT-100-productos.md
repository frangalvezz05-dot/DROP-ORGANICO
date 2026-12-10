# MEGAPROMPT · Analizar 100 candidatos y decidir (para la sesión LOCAL)

> **Cómo usarlo:** en la sesión «DROP ORGANICO LOCAL» (con Claude in Chrome) pega:
> `Descarga la rama claude/eager-dirac-x9n7c8 de GitHub, lee trebolly/MEGAPROMPT-100-productos.md y hazlo`

---

## 1. Tu papel
Eres el analista de producto de Trebolly. Tienes 100 candidatos que la sesión de la nube encontró el 10-dic-2026 **sin navegador**: son hipótesis, no ganadores. Tu trabajo es comprobarlos con datos vistos en pantalla, descartar rápido los malos y **decidir**:
- **1 producto orgánico** para lanzar (y 2 de reserva).
- **1 producto para Meta** (si alguno pasa M1-M7; si no, dilo).

## 2. Lo que tienes que leer antes (en este orden)
1. `.claude/skills/buscador-producto/SKILL.md` → es el método. Sus reglas mandan sobre este prompt si chocan.
2. `trebolly/mesa-mentores-metodo-busqueda.md` → método v2 (filtros O1-O7 y M1-M7).
3. `memoria/lecciones.md` y `memoria/estado.md`.
4. Los 4 archivos de candidatos: `trebolly/busquedas/2026-12-10-nube.json`, `-nube-2.json`, `-nube-3.json`, `-nube-4.json` (100 en total). Sus `notas` llevan la prioridad, lo que se sabe y lo que falta.

## 3. Reglas que no se saltan
- Solo mirar: nada de comentar, seguir, dar «me gusta», escribir ni comprar. Sin captchas ni trucos contra protecciones: si una web bloquea, se apunta y se pasa a otra fuente.
- Ritmo: 5-10 s entre páginas, **máximo 90 páginas y unos 75 minutos por pasada**; Instagram máximo 25 páginas; si sale «actividad inusual», se sale de esa web.
- Ningún dato que no hayas visto en pantalla. Lo estimado va en `notas` con [ESTIMACIÓN], nunca en un campo de dato.
- Antes de investigar un producto: `evaluar.py --visto "<producto>"`.
- Excluidos siempre: tallas, frágil, más de 2 kg, líquidos/aerosoles/baterías grandes, marcas, salud, armas, adultos, juguetes para menores de 3, productos de bebé. Eléctricos → nota «asesor (marcado CE)». Lo legal lo decide el asesor: tú solo lo marcas.
- Nada de promesas de salud, urgencia falsa ni reseñas inventadas; no se resuben vídeos de otros.
- No pagar, no pedir muestras, no crear nada en Shopify sin un «sí» de Fran en el chat.

## 4. Plan de trabajo (3 pasadas; no intentes los 100 en una)

### Pasada 1 · Prioridad A completa + criba de la B (unas 85 páginas)
1. **Sin navegador (5 min):** relee la lista y quita lo que ya choca con las reglas al leerlo (p. ej. si `lecciones.md` dice que la cortina LED ya se probó). Apunta el motivo.
2. **Prioridad A (16 productos), completa** con el apartado 3B de la skill: ola en España (`cuentas_es_30d` contando en los 30 primeros resultados de TikTok, `videos_100k_14d`, `dias_desde_primer_viral_es`), coste y días de envío (Dropea primero; si no está, AliExpress y se suma el envío), ancla en Amazon.es/Lidl, prueba de los 50 comentarios, O2, O4, O6, `gancho_viral`, `angulo_nuevo`. Unas 3 páginas por producto.
3. **Prioridad B (34), criba rápida:** 1 página por producto en Amazon.es. Si el mismo artículo cuesta menos de la mitad de nuestro precio → apunta `precio_amazon_lidl` y queda tumbado por ancla salvo `angulo_nuevo` claro.
4. Pasa el script: `python3 -I .claude/skills/buscador-producto/evaluar.py <archivo>` (en Windows, el Python de graphify). Guarda todo en `trebolly/busquedas/AAAA-MM-DD.json`.
5. Commit + push y actualiza `memoria/estado.md` con lo que queda.

### Pasada 2 · Completar las B que sobrevivieron + criba de la C
- Completa (3B) las B que pasaron la criba, de mejor a peor nota.
- Criba de la C (50) igual que la B, 1 página cada una. Las cocinas y gadgets baratos casi seguro caen por ancla: no pierdas más de 1 página en ellos.

### Pasada 3 · Completar las C supervivientes + verificar finalistas
- Completa las C que sobrevivan.
- **Verificación final de los 3 mejores** (apartado 3C de la skill): reabre su vídeo, su ficha de proveedor y su ancla para confirmar que los datos siguen igual.

## 5. Cómo decidir (criterio, en este orden)
1. Solo entra quien el script marque **FINALISTA**. Si nadie llega, el mejor «FALTAN SEÑALES» con nota alta se presenta como «prueba de bajo coste», diciéndolo claro.
2. Entre finalistas: más nota → ola EMERGENTE/FUERA_NO_AQUI antes que SUBIENDO, y SUBIENDO antes que ESTABLE (PICO solo con ángulo nuevo).
3. Desempates: proveedor en España de 24-72 h > margen medio más alto > demo posible con IA (sin muestra) > se vende hasta febrero (Reyes, cuesta de enero, San Valentín).
4. **Meta:** primero el ganador orgánico si da M1 (margen ≥ 35 €) a 59,90-79,90; si no, el mejor candidato con carril meta que pase M1-M7. Lanzamiento desde el 8-10 de enero.
5. Sé honesto: si los datos dicen que ninguno vale, la decisión correcta es «ninguno» y por qué.

## 6. Qué entregas a Fran (en el chat y en `trebolly/busquedas/AAAA-MM-DD-informe.md`)
- Resumen en 5 líneas: cuántos se miraron, cuántos cayeron y por qué filtro («Filtros que más tumban»), y la decisión.
- **Decisión orgánico:** producto, fase de la ola, precio y coste, margen suelto y medio, proveedor y días, enlaces (vídeo, proveedor, ancla), ángulo, 3 ganchos para los 3 primeros segundos, ¿IA o muestra?
- **2 de reserva** con lo mismo en corto.
- **Decisión Meta** (o «ninguno pasa» y por qué).
- Tabla de todos los mirados con veredicto. Cada cifra con [DATO], [CÁLCULO], [ESTIMACIÓN] u [OPINIÓN].
- Lo que necesita un «sí» de Fran: pedir muestra, crear la ficha en Shopify en borrador, consulta al asesor.
- Al final: cierra pestañas, actualiza `memoria/estado.md`, `memoria/lecciones.md` y `references/fuentes.md`, commit y push.

## 7. Los 100 candidatos
Prioridad (la puso la nube, [OPINIÓN]): **A** = más datos de venta o mejor momento, se mira entero en la pasada 1; **B** = buena pinta, criba en la pasada 1; **C** = dudoso (ancla barata, muy competido o sin cifras), criba en la pasada 2.
Las cifras vienen de rastreadores de terceros (FastMoss, Sell The Trend, Deviantly, Cruva, Dropified, Tradelle…) y son **estimaciones de esas herramientas, casi todas de EE. UU.**: no prueban que funcione en España. Las fuentes completas están en los `enlaces` de cada JSON.

| # | Prio | Producto | Carril | Precio | Archivo | Datos de la nube (resumen) |
|---|---|---|---|---|---|---|
| 1 | A | Proyector de ratón para gatos | organico | 34,9 | nube.json | [DATO 1-dic] cuenta catbeam.__ (EE. UU., alta nov-2026, un solo producto): mediana 171.000, máximo 9 M, vende a 46,95 €. En la web española no aparece como viral (búsqueda 10-dic) → posible FUERA_NO_AQUI. Ancla en España: láseres automáticos PetSafe 28,99-3… |
| 2 | A | Proyector de bichos para pisar (niños) | organico | 34,9 | nube.json | [DATO 1-dic] cuenta bugbop_ (Francia, alta nov-2026): mediana 53.850, máximo 21,9 M, vende a 66,95 €, pack de 2 a 113,82 €. No aparece en la web española (10-dic) → posible FUERA_NO_AQUI. Juguete eléctrico infantil: asesor (CE y edad mínima). |
| 3 | A | Rotuladores 3D que se hinchan con calor | organico | 29,9 | nube.json | [DATO 1-dic] doodle.puffco (EE. UU., alta sep-2026): mediana 29.250, máximo 5,8 M, 39 $ (2 kits 69 $). En España solo aparecen bolígrafos 3D de filamento (15,99-17,99 € en PcComponentes), que son otro producto. Pack natural (varios colores). |
| 4 | A | Tortuga de peluche que se mueve sola (perros) | organico | 29,9 | nube.json | [DATO 1-dic] pawslybud.us (España, alta oct-2026): mediana 39.000, máximo 1,1 M, vende a 27,95 € (tachado 48,95). Solo una cuenta española conocida → EMERGENTE si se confirma que empezó hace 30 días o menos. |
| 5 | A | Calentador de pies eléctrico tipo puff (USB) | organico | 34,9 | nube-2.json | [DATO 10-dic] Hay al menos una cuenta en español de un solo producto (@thewarmora) con este artículo; visitas no verificadas desde la nube. Va por USB, sin batería grande. Temporada: ahora hasta febrero. Local: contar cuentas ES (si hay 4 o más, está SUBIEN… |
| 6 | A | Pizarra LED de dibujo para niños | organico | 29,9 | nube-3.json | [DATO Deviantly, TikTok Shop EE. UU., 13-nov a 10-dic-2026] 93.157 unidades en 28 días, 1,57 M$ de ingresos estimados, precio medio 16,87 $, valoración 4,2 (11,6 mil). Las cifras son estimaciones del rastreador, no de TikTok. Juguete: comprobar edad mínima … |
| 7 | A | Hucha de madera con reto de ahorro | organico | 29,9 | nube-3.json | [DATO Tradelle, 10-nov-2026] coste 2,96 $, venta 24,99 $, unas 620.000 búsquedas al mes (estimación de Tradelle, mundial), 20 tiendas compitiendo. [ESTIMACIÓN] riesgo de ancla barata en Amazon.es: comprobar. Sin electricidad ni batería. [CÁLCULO con el cost… |
| 8 | A | Manta eléctrica de sofá | meta | 59,9 | nube-3.json | [DATO Cruva, TikTok Shop Reino Unido, 23-oct a 21-nov-2026] una manta eléctrica (marca RABAE) fue la n.º 1 del Reino Unido con 4,41 M£ en 30 días. Unidades y precio no visibles. Vender genérico. Peso: comprobar que baja de 2 kg. Eléctrico: asesor (marcado C… |
| 9 | A | Caja sorpresa de squishies tipo dumpling | organico | 29,9 | nube-4.json | [DATO Sell The Trend, 6-dic-2026, sin periodo ni región] modelo JOYIN: 1.904.698 unidades y 114,26 M$ totales, n.º 1 en juguetes antiestrés. [DATO FastMoss, EE. UU., oct-2026] set navideño de dumplings JOYIN 23.649 unidades. Vender genérico, sin la marca. |
| 10 | A | Kit DIY de squishy mochi | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 21.844 unidades a 24,80-39,80 $ (PlayMagix); otro kit (Julutile) fue el juguete n.º 1 de octubre con 574.622 $. Reyes y regalo de cumpleaños. |
| 11 | A | Kit para hacer molde de manos en pareja | organico | 34,9 | nube-4.json | [DATO FastMoss, EE. UU., dic-2025] 24.898 unidades, 779.007 $ (Luna Bean, 29,30 $); ventas diarias +24 % a principios de nov-2026. Ángulo: San Valentín (14-feb) y recuerdo de pareja. Comprobar que el polvo de moldeo no da problemas en el envío. |
| 12 | A | Cartas de conversación en familia/pareja (en español) | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., dic-2025] 18.774 unidades, 732.186 $ (TALES, 30 $); ventas diarias +398 % a principios de nov-2026. Habría que crear nuestra versión en español (imprenta bajo demanda); no copiar las preguntas de la marca. Versión pareja para San Va… |
| 13 | A | Cubierta de parabrisas antihielo | organico | 29,9 | nube-4.json | [DATO Sell The Trend, lista mensual] 66.645 $ de ingresos estimados, compra 3,75 $, venta 39,95 $. BuzzFeed enlaza una demo de TikTok. [ESTIMACIÓN] en España solo sirve en zonas de helada (norte, interior): segmentar el contenido. |
| 14 | A | Burlete/cinta para tapar rendijas de puertas y ventanas | organico | 29,9 | nube-4.json | [DATO Sell The Trend, resumen del modelo, comprobar] 49.425 $ estimados, compra 0,99 $, venta 24,95 $. Ángulo: el frío que entra por la puerta. Prohibido prometer un ahorro concreto en la factura. |
| 15 | A | Esterilla autocalentable para mascotas (sin enchufe) | organico | 34,9 | nube-4.json | [DATO Crevio] aparece en su lista de productos para dropshipping 2026, sin cifras. Invierno, sin electricidad ni batería. Medir la ola en local. |
| 16 | A | Calientatazas USB | organico | 29,9 | nube-4.json | [DATO FFOrder] precio de venta 18-32 $, margen 60-72 % (cifras de la página, no de mercado). Invierno y teletrabajo. Eléctrico: asesor (marcado CE). |
| 17 | B | Juguete de pájaro que aletea para gatos | organico | 29,9 | nube.json | Citado como juguete viral para gatos en listas de EE. UU. (fuentes de afiliados, sin cifras). Comprobar en TikTok España y el precio en Amazon.es (puede haber ancla barata). |
| 18 | B | Lanzador automático de pelotas para perros | meta | 69,9 | nube.json | Aparece en la página de tendencias de mascotas de TikTok (oct-2026, EE. UU.). Valor percibido alto (encaja en Meta). Comprobar coste (debe ser ≤ 15 € a 69,90) y Amazon.es. |
| 19 | B | Manta calefactable ponible | meta | 59,9 | nube.json | Enero = frío; Marc la puso en su lista de Q4 (coste ~30 € → venta 45-50 €, vídeo 60bXbijGM6U). Con ese coste no llega a 35 € de margen en Meta: solo si el coste en Dropea es ≤ 7 €. Eléctrico: asesor. |
| 20 | B | Juguete topo para gatos con plumas giratorias | organico | 29,9 | nube-2.json | [DATO 10-dic] Sale en varias páginas de TikTok de juguetes interactivos para gato (modelo de marca Happycode; vender el genérico). Sin cifras de visitas verificadas. Recargable (batería pequeña). Local: buscar cuentas ES, coste Dropea/AliExpress, prueba de … |
| 21 | B | Juguete escondite recargable para gatos | organico | 29,9 | nube-2.json | [DATO 10-dic] Página de TikTok propia («interactive hide and seek cat toys»): imita la caza, carga USB-C, se para solo. Sin visitas verificadas. Local: medir ola en ES y ancla en Amazon.es. Eléctrico: asesor (marcado CE). |
| 22 | B | Mini impresora de pegatinas | organico | 34,9 | nube-2.json | [DATO] La versión de marca (Hapiko StickerBox) se agotó dos veces en otoño de 2026 en EE. UU. y no llega antes de Navidad. Vender solo el genérico, sin usar la marca. [ESTIMACIÓN] posible FUERA_NO_AQUI. Ventaja: venta de rollos de papel (recompra). Local: c… |
| 23 | B | Soporte con altavoz por inducción 5 en 1 | organico | 34,9 | nube-3.json | [DATO Deviantly, TikTok Shop EE. UU., 13-nov a 10-dic-2026] 106.352 unidades en 28 días, 2,34 M$ estimados, precio medio 21,99 $, valoración 4,7 (40,3 mil). Modelo de marca PUTARE: vender el genérico. Eléctrico: asesor (marcado CE). |
| 24 | B | Afilador de cuchillos de rodillo | organico | 34,9 | nube-3.json | [DATO Tradelle, 10-nov-2026] coste 7,93 $, venta 39,99 $, unas 520.000 búsquedas al mes, 146 tiendas compitiendo ([ESTIMACIÓN] competido: posible PICO). Demo de antes y después (corte de tomate/papel): necesita muestra real. Regalo para padres/cocinillas. [… |
| 25 | B | Pack de juguetes antiestrés (8 piezas) | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 19.408 unidades (JOYIN, 14-27 $); n.º 6 de juguetes con 356.956 $. |
| 26 | B | Squishy de fideos | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., semana del 2-nov-2026] n.º 3 de juguetes con 184.646 $ (11 $). [DATO Dropified, rastreador TokConnect] unos 45.000 en 30 días. Precio bajo: vender en pack. |
| 27 | B | Squishy cubo de queso | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 15.725 unidades (11,80-15,80 $). Vender en pack. |
| 28 | B | Peluche con forma de lata de bebida | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 25.515 unidades (16 $), n.º 4-5 de juguetes. Sin marcas de bebidas reales (riesgo de marca: asesor). |
| 29 | B | Kit de caja sensorial de construcción | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 23.850 unidades (Klever Kits/JOYIN, 19-24 $). Comprobar edad mínima y piezas pequeñas. |
| 30 | B | Kit de hadas de agua mágica | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., dic-2025] 24.856 unidades, 896.231 $; ventas diarias +98 % a principios de nov-2026. Lleva gel: comprobar envío y edad. |
| 31 | B | Juego de fiesta de apilar colores | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., semana del 2-nov-2026] n.º 7 de juguetes (Relatable, 22 $), sin cifra de ventas. |
| 32 | B | Microscopio para niños | organico | 34,9 | nube-4.json | [DATO FastMoss] SEEKID 1000X a 28,20-29 $, en su lista de juguetes 2026, sin cifras de ventas. |
| 33 | B | Cámara digital para niños | organico | 34,9 | nube-4.json | [DATO Dropified, resumen del modelo] 19.300 vendidas en AliExpress, mayorista 21,99-24,79 $: coste alto para 34,90, comprobar. Eléctrico: asesor (marcado CE). |
| 34 | B | Colgante de peluche dumpling para el móvil | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 23.464 unidades (11,80-17,80 $). Vender en pack de 2-3. |
| 35 | B | Peluche con peso | organico | 29,9 | nube-4.json | [DATO Dropified] 637 vendidos, mayorista 7,75-12,13 $. Sin promesas de calmar la ansiedad (salud). |
| 36 | B | Kit de lanzador de aviones de papel | organico | 34,9 | nube-4.json | [DATO Sell The Trend] 36.045 $ estimados, compra 13,95 $, venta 39,95 $. Coste alto: comprobar. |
| 37 | B | Kit de manualidades de flores | organico | 29,9 | nube-4.json | [DATO Sell The Trend, resumen del modelo] 46.785 $ estimados, compra 5,37 $, venta 29,95 $. |
| 38 | B | Almohada de espuma viscoelástica | organico | 34,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] n.º 1 en ropa de cama: 46.017 unidades (VIPfree, 32 $). Sin promesas de salud (nada de cervicales ni dolor). Voluminosa: comprobar envío. |
| 39 | B | Luces LED con sensor de movimiento para armario | organico | 29,9 | nube-4.json | [DATO Crevio] en su lista 2026, sin cifras. Enero: ordenar la casa. Eléctrico: asesor (marcado CE). |
| 40 | B | Reloj digital de pared con fecha y día | organico | 34,9 | nube-4.json | [DATO Dropified, resumen del modelo] mayorista 11,85-26,84 $, pocas ventas. Ángulo: regalo para abuelos (sin promesas médicas). Eléctrico: asesor (marcado CE). |
| 41 | B | Mini calefactor de enchufe | organico | 34,9 | nube-4.json | [DATO Dropified, rastreador TokConnect] unas 8.400 unidades en 30 días; mayorista 12,25-15,09 $. Riesgo de seguridad alto: asesor (marcado CE) obligatorio antes de nada. |
| 42 | B | Comedero lento tipo rompecabezas para perros | organico | 29,9 | nube-4.json | [DATO Dropified, resumen del modelo] 2.700 vendidos, mayorista 3,54-10,63 $. Ancla Amazon probable: comprobar. |
| 43 | B | Fuente de agua con filtro para mascotas | organico | 34,9 | nube-4.json | [DATO Dropified, resumen del modelo] 491 vendidos, mayorista 8,34-22,14 $. Eléctrico: asesor (marcado CE). |
| 44 | B | Hamaca de ventana con ventosas para gatos | organico | 29,9 | nube-4.json | [DATO TikTok Made Me Buy This] 18 $, aguanta hasta 30 libras según la página. Demo muy visual. |
| 45 | B | Localizador Bluetooth para mascotas | organico | 29,9 | nube-4.json | [DATO AliShopping Tools] 5-15 $ (Bluetooth). Decir claramente que es Bluetooth, no GPS. Eléctrico: asesor (marcado CE). |
| 46 | B | Comedero automático programable | meta | 69,9 | nube-4.json | [DATO AliShopping Tools] 20-50 $ básico. Coste máximo a 69,90: unos 15,3 € [CÁLCULO]. Eléctrico: asesor (marcado CE). |
| 47 | B | Rosa eterna con osito (San Valentín) | meta | 59,9 | nube-4.json | [DATO página de TikTok Shop, sin fecha] cajas de rosa con 301 y 2.500 vendidas. Lanzar el 8-10 de enero para San Valentín. Coste máximo a 59,90: unos 7,2 € [CÁLCULO]; si cuesta más, 69,90. |
| 48 | B | Marco de fotos digital wifi | meta | 69,9 | nube-4.json | [DATO AliShopping Tools, nov-2026] 30-70 $, en su lista de lo más vendido de TikTok Shop, sin unidades. Ángulo: regalo para abuelos. Eléctrico: asesor (marcado CE). |
| 49 | B | Timbre con cámara inalámbrico | organico | 34,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 27.757 unidades (12,60 $). Graba a personas: privacidad, asesor. Eléctrico: asesor (marcado CE). |
| 50 | B | Lámpara calentadora de velas | organico | 34,9 | nube-4.json | [DATO Hypersku, oct-2026] categoría en tendencia en el cuarto trimestre (sin cifras de producto). Ambiente de invierno, demo con IA. Eléctrico: asesor (marcado CE). |
| 51 | C | Mini selladora de bolsas | organico | 29,9 | nube.json | Viral de «TikTok me hizo comprarlo» (CJ, lista 2026). [ESTIMACIÓN] el ancla en Amazon suele estar en unos 10 €: comprobar. Probable descarte por comentarios de «en Amazon está más barato». |
| 52 | C | Pelota que se mueve sola para perros | organico | 29,9 | nube-2.json | [DATO 10-dic] Aparece en la página «dog gadget» de TikTok 2026. [ESTIMACIÓN] riesgo de copia barata en Amazon/Temu: comprobar ancla. Batería pequeña. Eléctrico: asesor (marcado CE). |
| 53 | C | Bol lamedor giratorio para perros | organico | 29,9 | nube-2.json | [DATO 10-dic] Sale en la página de TikTok de productos de mascota más vendidos 2026 (junto a correa con adsorción y puerta de baño). Sin visitas verificadas. [ESTIMACIÓN] coste bajo (2-5 €) pero ancla barata probable: si en Amazon.es está a menos de 15 €, s… |
| 54 | C | Lámpara proyectora de atardecer | organico | 29,9 | nube-2.json | [DATO] un vídeo con 377.700 me gusta; en EE. UU. se vendía a 14-20 $ (artículo de hace más de un año). [ESTIMACIÓN] producto ya visto (posible SATURADO/PICO): solo sirve con ángulo nuevo (fondo para grabar contenido, días grises de invierno, regalo de Reyes… |
| 55 | C | Asa de kettlebell para mancuernas | organico | 29,9 | nube-3.json | [DATO Tradelle, 10-nov-2026] coste 6,49 $, venta 34,99 $, unas 1.700 búsquedas al mes, +37 % interanual, solo 4 tiendas compitiendo. Peso del producto: comprobar (límite 2 kg). Sin promesas de salud. [CÁLCULO con el coste de Tradelle] No llega al margen ni … |
| 56 | C | Power bank magnético 5000 mAh | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] n.º 1 en electrónica: 45.489 unidades (12 $); semana 19-25 oct: 13.207. Batería: comprobar que el proveedor la envía. Ancla Amazon muy barata probable. |
| 57 | C | Pizarra LCD de escritura para niños | organico | 29,9 | nube-4.json | [DATO Accio] mayorista 0,55-2,07 $ en Alibaba. Ancla muy barata: solo en pack o con ángulo nuevo. |
| 58 | C | Picador de verduras multicuchilla | organico | 29,9 | nube-4.json | [DATO Toast Fried] modelo de marca: 10.000+ vendidos el último mes en Amazon EE. UU. a 25,98 $. [DATO Dropified] 2.300 vendidos. Ancla Amazon: comprobar. |
| 59 | C | Pelador giratorio de verduras | organico | 29,9 | nube-4.json | [DATO Toast Fried] 10.000+ el último mes en Amazon EE. UU. a 9,99 $. Ancla barata: casi seguro cae en O3/M2. |
| 60 | C | Sujetador para cortar cebolla | organico | 29,9 | nube-4.json | [DATO Toast Fried] 3.000+ el último mes en Amazon EE. UU. a 8,98 $. Ancla barata. |
| 61 | C | Colador de clip para ollas | organico | 29,9 | nube-4.json | [DATO Toast Fried] 3.000+ el último mes en Amazon EE. UU. a 14,99 $. |
| 62 | C | Prensa para galletas | organico | 34,9 | nube-4.json | [DATO Sell The Trend] 56.445 $ estimados, compra 7,15 $, venta 39,95 $. Más de Navidad: puede caer en O5. |
| 63 | C | Moldes de silicona para freidora de aire | organico | 29,9 | nube-4.json | [DATO Dropified] 870 vendidos, mayorista 4,77-7,04 $. Ancla Amazon barata probable. |
| 64 | C | Bolsas de silicona reutilizables | organico | 29,9 | nube-4.json | [DATO Sell The Trend, resumen del modelo] 53.205 $, compra 1,23 $, venta 29,95 $. |
| 65 | C | Tabla de cortar sobre el fregadero | organico | 34,9 | nube-4.json | [DATO Dropified] pocas ventas, mayorista desde 10,61 $. |
| 66 | C | Molde para hamburguesas | organico | 29,9 | nube-4.json | [DATO Sell The Trend] 30.675 $, compra 10,74 $, venta 29,95 $. |
| 67 | C | Soporte elevado para comederos | organico | 34,9 | nube-4.json | [DATO Dropified, resumen del modelo] 681 vendidos, mayorista 12,08-15,63 $. |
| 68 | C | Pelota dispensadora de premios | organico | 29,9 | nube-4.json | [DATO TikTok Made Me Buy This] 16 $. |
| 69 | C | Botella de agua portátil para perros | organico | 29,9 | nube-4.json | [DATO TikTok Made Me Buy This] 12 $. Ancla barata probable. |
| 70 | C | Mochila transportadora con ventana para mascotas | meta | 59,9 | nube-4.json | [DATO AliShopping Tools] 15-35 $ en AliExpress. Coste máximo a 59,90: unos 7,2 € [CÁLCULO]: probablemente subir a 69,90. |
| 71 | C | Soporte de baño tipo hamaca para mascotas | meta | 79,9 | nube-4.json | [DATO Sell The Trend, resumen del modelo] 91.815 $, compra 23,36 $, venta 79,95 $. Coste máximo a 79,90: unos 23 € [CÁLCULO]. |
| 72 | C | Rascador de hielo eléctrico | meta | 79,9 | nube-4.json | [DATO Dropified, rastreador] unas 8.600 unidades en 30 días; mayorista 21,09-26,29 $. [ESTIMACIÓN] poco mercado en España. Eléctrico: asesor (marcado CE). |
| 73 | C | Funda de volante calefactable | organico | 34,9 | nube-4.json | [DATO SheKnows] aparece en su lista de invierno, sin cifras. Eléctrico: asesor (marcado CE). |
| 74 | C | Soporte magnético de móvil para coche | organico | 29,9 | nube-4.json | [DATO Dropified, resumen del modelo] 45.100 vendidos en AliExpress, mayorista 5,39-6,19 $. Ancla Amazon muy barata. |
| 75 | C | Tiras LED para el interior del coche | organico | 29,9 | nube-4.json | [DATO Dropified, resumen del modelo] 40.900 vendidos, mayorista 5,94-16,96 $. Luces en el coche: asesor (normativa). Eléctrico: asesor (marcado CE). |
| 76 | C | Funda para llevar el móvil colgado | organico | 29,9 | nube-4.json | [DATO Sell The Trend, resumen del modelo] 40.515 $, compra 5,46 $, venta 29,95 $. |
| 77 | C | Vaso térmico con pajita (genérico) | organico | 34,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] los de marca HydroJug: 15.996 y 10.691 unidades. [DATO Accio] genérico 2,39-7,80 $ en Alibaba. Muy competido. |
| 78 | C | Set de velas aromáticas para regalo | organico | 29,9 | nube-4.json | [DATO AliShopping Tools, nov-2026] 12-25 $ el set, sin unidades. San Valentín. |
| 79 | C | Mini humidificador de escritorio | organico | 29,9 | nube-4.json | [DATO AliShopping Tools, nov-2026] 10-25 $, sin unidades. Sin promesas de salud. Eléctrico: asesor (marcado CE). |
| 80 | C | Cargador inalámbrico magnético plegable | organico | 29,9 | nube-4.json | [DATO AliShopping Tools, nov-2026] 15-35 $, sin unidades. Ancla Amazon. Eléctrico: asesor (marcado CE). |
| 81 | C | Soporte de aluminio para portátil | organico | 29,9 | nube-4.json | [DATO FFOrder] venta 22-38 $, margen 55-72 %. Ancla Amazon barata. |
| 82 | C | Bolsas de vacío para debajo de la cama | organico | 29,9 | nube-4.json | [DATO FFOrder] venta 16-26 $ (pack de 4). Enero: ordenar. Ancla Amazon barata. |
| 83 | C | Separadores de cajón de bambú | organico | 29,9 | nube-4.json | [DATO FFOrder] venta 22-32 $. Enero: ordenar. |
| 84 | C | Medidor láser de distancias | meta | 79,9 | nube-4.json | [DATO Dropified] 5.400 vendidos, rastreador unas 5.900 en 30 días; mayorista 21,72-42,62 $. Coste máximo a 79,90: unos 23 € [CÁLCULO]. Eléctrico: asesor (marcado CE). |
| 85 | C | Impresora de etiquetas portátil | meta | 79,9 | nube-4.json | [DATO Tradelle, 10-nov-2026] coste 22,68 $, venta 49,99 $, unas 550.000 búsquedas al mes, 7 tiendas. Enero: ordenar. Eléctrico: asesor (marcado CE). |
| 86 | C | Máquina de sonidos ambientales | meta | 79,9 | nube-4.json | [DATO Tradelle, 10-nov-2026] coste 17,19 $, venta 69,99 $, unas 250.000 búsquedas, +8 %, 6 tiendas. Sin promesas de dormir mejor (salud). Eléctrico: asesor (marcado CE). |
| 87 | C | Lámpara de pie de esquina RGB | meta | 79,9 | nube-4.json | [DATO Dropified] pocas ventas, mayorista 22,34-81,31 $. Peso: comprobar 2 kg. Eléctrico: asesor (marcado CE). |
| 88 | C | Aro de hula hoop con peso | organico | 34,9 | nube-4.json | [DATO Tradelle] coste 7,98 $, venta 34,99 $, unas 42.000 búsquedas, 340 tiendas: muy competido (posible PICO). Solo con ángulo nuevo. Sin promesas de adelgazar. |
| 89 | C | Luces de cortina LED | organico | 29,9 | nube-4.json | [DATO Dropified, rastreador TokConnect hasta el 21-nov-2026] unas 22.000 unidades en 30 días (un anuncio). OJO: la cortina LED ya salió en la prueba retro del método: mirar memoria/lecciones.md por si ya se probó. Eléctrico: asesor (marcado CE). |
| 90 | C | Organizador plegable para el maletero | meta | 79,9 | nube-4.json | [DATO Dropified, resumen del modelo] 4.900 vendidos, mayorista 8,46-25,77 $. Voluminoso. |
| 91 | C | Manta de felpa estampada | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] mantas de 50x60 pulgadas: 13.859 (con licencia, no usar) y 11.676 unidades (15-39 $). Producto muy común: solo con diseño propio. |
| 92 | C | Archivador para cartas coleccionables | organico | 29,9 | nube-4.json | [DATO Crevio] en su lista 2026, sin cifras. Sin marcas ni personajes con licencia. |
| 93 | C | Localizador Bluetooth para llaves y mochilas | organico | 29,9 | nube-4.json | [DATO Crevio] en su lista 2026, sin cifras. Ancla Amazon barata. Eléctrico: asesor (marcado CE). |
| 94 | C | Cesto de ropa con canasta de baloncesto | organico | 34,9 | nube-4.json | [DATO Dropified] mayorista 12,09-32,79 $, voluminoso. |
| 95 | C | Squishy de araña con purpurina | organico | 29,9 | nube-4.json | [DATO Dropified] mayorista 3,55-4,59 $. Vender en pack. |
| 96 | C | Tortuga de ganchillo (amigurumi) | organico | 29,9 | nube-4.json | [DATO Easync] precio 4,99 $, coste 1,89 $, Google Trends +30 % en 5 años. Ancla barata. |
| 97 | C | Llavero mini sorpresa | organico | 29,9 | nube-4.json | [DATO FastMoss, EE. UU., oct-2026] 4.281 unidades (marca COLDEST, 10 $). Vender en pack. |
| 98 | C | Cartera magnética para el móvil | organico | 29,9 | nube-4.json | [DATO Crevio] en su lista 2026, sin cifras. Ancla Amazon. |
| 99 | C | Vinilos decorativos de pared despegables | organico | 29,9 | nube-4.json | [DATO Hypersku, oct-2026] decoración adhesiva en tendencia en el cuarto trimestre, sin cifras. Diseños propios, sin personajes con licencia. |
| 100 | C | Alfombrilla de escritorio grande con organizador de cables | organico | 29,9 | nube-4.json | [DATO Crevio] alfombrillas y organizadores de cables en su lista 2026, sin cifras. |
## 8. Descartados por la nube (no los vuelvas a buscar salvo que Fran lo pida)
Calentador de manos con batería grande, Ninja SLUSHi y NeeDoh (marca), coche teledirigido para gatos (Action a 9,99 €), consola retro con juegos precargados (derechos de autor), juego de cartas para adultos, figuras POP MART y Labubu (marca), arenero autolimpiable y árbol para gatos (más de 2 kg), arnés antitirones e impermeable para perros (tallas), kit de hierba para gatos (semillas), aceitera de cristal y copas (frágil), descongelador «electromagnético» (promesa falsa), artículos de Navidad, Halloween, Pascua y verano (no se venden en las próximas 6 semanas), aro con peso y proyector de estrellas (saturados), licuadora portátil, gadgets de belleza y masaje (salud).
