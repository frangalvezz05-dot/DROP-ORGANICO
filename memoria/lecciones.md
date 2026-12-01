# Lecciones aprendidas

_Formato: fecha · fase · qué pasó · causa · qué cambiamos._

## 03-nov-2026 · avatar-angulos meal-prep
- YouTube devuelve 429/captcha tras ~6 peticiones paralelas a páginas de vídeo: hacerlo secuencial y con pausas; las páginas de búsqueda y de canal cargan.
- Amazon: los listados dan cifras, pero las reseñas piden login. Goodreads sí muestra reseñas completas y sirve para el "hueco". Gumroad muestra reseñas de compradores (algunas parecen sembradas: marcar y no usar).
- Reddit nuevo (`www.reddit.com/r/.../top/?t=year`) carga títulos; old.reddit pide login.

## 01-dic-2026 · Trebolly · perfiles de Instagram
- Dos sesiones de la nube no pudieron leer los perfiles: no tienen Claude in Chrome y Instagram devuelve 429 a la nube. Causa: el prompt se abrió en una sesión de la nube. Cambio: los análisis de Instagram se pegan en el panel de Claude in Chrome y el informe se trae a la nube para guardarlo.
- «Cuentas similares» de Instagram muestra contactos personales, no tiendas: buscar cuentas parecidas por palabra clave, hashtags o la Biblioteca de anuncios.
- Para clasificar cuentas de producto, mirar la mediana de visitas de los 12 últimos reels, no los seguidores ni el máximo.
