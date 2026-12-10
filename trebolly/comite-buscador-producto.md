# Comité de la skill buscador-producto (10-dic-2026)
Las perspectivas de los expertos las ha adoptado Claude: no son personas reales. Fuentes: ver `references/fuentes.md`.

## ¿Ya existía algo parecido?
- La skill pública más instalada (nexscope-ai `dropshipping-product-research`, unas 961 instalaciones en skills.sh) **casi no tiene contenido**: ni criterios ni fuentes ni números.
- Se aprovecha una idea suya: tener en cuenta el peso, lo frágil y el riesgo de devolución. Va en la regla de exclusiones.

## Notas (primera vuelta → final)
| Experto | 1.ª | Final | Problema principal y cambio |
|---|---|---|---|
| Ingeniero de skills | 7 | 9 | El presupuesto de páginas no cuadraba (40 candidatos × 4 páginas > 90) → cribado rápido y reparto 35/45/10 |
| Defensor de Fran | 8 | 8 | Ninguno crítico; informe corto y sin tecnicismos |
| Verificador de datos | 6 | 8 | Umbrales de ola y alcance de Meta sin marcar → [ESTIMACIÓN] y dato de Meta corregido |
| Abogado del diablo | 6 | 8 | Riesgo para las cuentas personales → tope de 25 páginas en Instagram, cortar ante «actividad inusual», no resubir vídeos |
| Cazador de tendencias | 7 | 9 | Faltaba el radar de cuentas nuevas de un solo producto (nuestro patrón) y el gancho del viral |
| Media buyer de Meta | 7 | 8 | Meta en fase emergente sin anunciantes = sin prueba → M7 |
| Analista financiero | 7 | 8 | IVA del coste del producto → opción en config.json (la decide el asesor) |
| Logística | 7 | 8 | Una ola dura semanas → en emergente y subiendo, primero proveedor de 24-72 h |
| Normas y plataformas | 7 | 8 | Eléctricos (marcado CE) → nota para el asesor; navegación a ritmo de persona |
| Analista de datos | 6 | 8 | Cómo contar cuentas y peso de la nota → método de conteo definido y pesos marcados como estimación |

**Media final: 8,2. Ninguna nota por debajo de 6. Ningún problema crítico abierto.**

## Rechazado
- Rellenar los datos que falten con estimaciones de la IA. **Motivo:** convierte el informe en suposiciones. Lo que no se ve va vacío.

## Prueba en seco
- «busca producto» → se activa, pregunta una vez y hace la pasada. **OK.**
- «busca para Meta, mascotas» con Chrome cerrado → se para y avisa. **OK.**
- «radar de olas con lo que tengas, sin navegador» → no inventa datos y lo dice. **OK.**
- «hazme los guiones del quitapelos» → no se activa: es trabajo del guionista. **OK.**

## Comprobaciones técnicas
- `evaluar.py --prueba` sale «TODO BIEN» con 6 casos conocidos.
- Lee JSON con comas y comillas en los nombres.
- Reconoce productos ya vistos aunque se escriban distinto.
- Descripción de 515 caracteres.
- Sin claves ni comandos peligrosos.

## Limitaciones que siguen
- La navegación con Chrome no se ha podido probar desde la nube.
- Los textos de la pantalla de cada web pueden cambiar.
- Los umbrales de ola son una estimación inicial.
