# Instrucciones para Claude en este proyecto

## Lo primero (relevo «Orgánico Variant»)
Si abres este proyecto desde el repositorio `organico-variant`, o Fran te dice «sigue», lee `EMPIEZA-AQUI.md` y haz la tarea pendiente que indica. En ese repositorio se trabaja en la rama `main`.

Lee `00-LEEME-PRIMERO.md` y `.claude/skills/organico-ebook/SKILL.md` al empezar. Cumple sus reglas siempre.

## Buscar producto
Si Fran dice «busca producto» (o «busca productos ganadores», «pasada de búsqueda»), usa la skill `.claude/skills/buscador-producto/SKILL.md`. Solo funciona en la sesión LOCAL con Claude in Chrome.

## Usuario
Fran. Estudiante de Marketing, trabaja sin código. Respuestas en español, directas, sin tecnicismos.
Si una tarea necesita código, lo ejecutas tú; a Fran no le pides que programe.

## Ahorro de tokens
- Antes de releer archivos del `corpus/`, consulta el grafo: `graphify-out/` (skill graphify).
  graphify en Windows: `C:\Users\frangalveez\.graphify-venv\Scripts\graphify.exe`
- Tras añadir transcripciones nuevas, reconstruye el grafo: `/graphify corpus`.
- Delega tareas simples en los agentes de `.claude/agents/` (usan Haiku).
- Usa Sonnet solo si Fran escribe "mucha atención".

## Permisos
Nunca publicar, pagar, crear cuentas ni contactar a nadie sin un "sí" explícito de Fran en el chat.
Todo lo de Shopify se crea en **borrador**.

## Memoria (retroalimentación)
- `memoria/metodo.md`: método extraído de los referentes (fuente de verdad).
- `memoria/lecciones.md`: qué funcionó y qué no en cada ciclo. Léelo antes de cada fase y actualízalo al acabarla.
- `memoria/decisiones.md`: decisiones tomadas y por qué.

## Relevo entre sesiones (local ↔ nube)
Fran trabaja en dos sesiones: "DROP ORGANICO LOCAL" (su ordenador) y "DROP NUBE" (en la nube).
Para que una pueda seguir donde se quedó la otra:
- Después de cada paso importante, actualiza `memoria/estado.md` (fase actual, qué está hecho, qué falta, siguiente paso exacto, archivos tocados).
- Luego guarda y sube los cambios a GitHub (commit + push). Lo que no se sube, la otra sesión no lo ve.
- Al empezar una sesión: descarga lo último de GitHub (todas las ramas), lee `memoria/estado.md` y continúa desde "Siguiente paso".
