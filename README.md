# LA TEORÍA DEL FUTBOLISTA COLOMBIANO — Edición 06
**El talento no basta.** Creado por Didier Peñaranda Díaz · Barranquilla, Colombia · [@vxdidier.19](https://instagram.com/vxdidier.19).

## 1. Abrir y utilizar
Descomprime el ZIP. Abre `index.html` directamente en Chrome, Edge o Firefox; no requiere Node, npm, un servidor de aplicaciones ni compilación. Mantén los archivos juntos. Existe también una edición HTML autónoma (descarga separada) para vista local: no es la versión recomendada para publicar, porque el manifest, el sitemap y las imágenes sociales son recursos independientes.

## 2. Estructura
| Archivo | Función |
|---|---|
| `index.html` | Portada original de edición 04, contenido editorial, diálogos, metadatos, JSON-LD y directorio de 42 casos |
| `estilos.css` | Diseño de edición 05 y portada 04 adaptados, responsive, impresión, foco y movimiento reducido |
| `app.js` | Lector, hash, filtros, guardados, paginación, comparador, observatorio, simulador, quiz, compartir y tarjetas PNG |
| `casos.json` | **Fuente maestra**: 42 casos y 87 referencias; campos de revisión y licencias |
| `datos.js` | Copia JS para abrir sin fetch ni servidor |
| `sincronizar.py` | Regenera datos.js desde casos.json con validación básica; opcional para edición |
| `configurar_url.py` | Sustituye la URL de ejemplo en metadatos, JSON-LD, robots y sitemap |
| `og-image.png` | Imagen social propia 1200 × 630 |
| `favicon.svg`, `icon-192.png`, `icon-512.png`, `manifest.webmanifest` | Identidad visual y manifest |
| `robots.txt`, `sitemap.xml`, `404.html` | Archivos de publicación |
| `INFORME.md`, `PLAN_LANZAMIENTO.md`, `pruebas.json` | Auditoría, lanzamiento y evidencia de pruebas |

## 3. Publicación en GitHub Pages, paso a paso
1. Antes de publicar, revisa las reservas de `INFORME.md`, especialmente hechos extradeportivos, y verifica fuentes y contexto. No sustituyas una sanción deportiva por una afirmación de responsabilidad penal.
2. Crea un repositorio público llamado `la-teoria-del-futbolista-colombiano` en GitHub. Si ya tienes el repositorio, utiliza el existente y conserva un respaldo de la versión anterior.
3. Identifica tu URL: `https://TU-USUARIO.github.io/la-teoria-del-futbolista-colombiano/` (o tu dominio real). **No publiques el canonical de ejemplo**. Con Python instalado, abre una terminal en la carpeta y ejecuta `python configurar_url.py https://TU-USUARIO.github.io/la-teoria-del-futbolista-colombiano/` reemplazando el usuario por el real. También puedes reemplazar `https://example.com/la-teoria/` manualmente en index.html, sitemap.xml y robots.txt. La URL debe terminar en `/`. La edición autónoma está destinada a vista local; publica la modular.
4. En GitHub, Add file → Upload files. Sube los archivos del proyecto a la raíz de la rama main; no subas solo el ZIP ni una carpeta que oculte index.html. Commit changes.
5. Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save. Abre la URL que muestra GitHub cuando finalice el despliegue.
6. Comprueba desde el celular la portada, enlaces a casos (`#caso-quintero`), guardados y descarga de PNG. Comprueba la respuesta 404. En un repositorio de proyecto, robots.txt bajo la subruta no controla el rastreo de todo el host: Google solo consulta `/robots.txt` del host. No necesitas bloquear el rastreo.
7. En Google Search Console, añade propiedad de tipo prefijo de URL con la dirección publicada. Verifica propiedad con la etiqueta HTML de Google (se conserva la etiqueta heredada; comprueba que corresponde a tu cuenta). Inspecciona la URL pública y solicita indexación. Envía `sitemap.xml` desde Sitemaps.
8. Comprueba la imagen social abriendo un enlace en WhatsApp y X. La imagen OG necesita una dirección HTTPS pública y accesible. Los enlaces con hash abren el expediente en el navegador, pero no son páginas indexables independientes; las redes que no ejecutan JS muestran la vista previa general. Una futura edición multipágina permitiría posicionar cada expediente por separado.
9. Mide Lighthouse desde DevTools en la página publicada, con perfil móvil y escritorio; revisa accesibilidad y contraste. Consulta Search Console para cobertura, impresiones y consultas. No hay garantía de ranking ni plazo de indexación.

## 4. Cómo agregar o corregir un caso
1. Edita `casos.json`. Duplica un objeto de `casos` como base, asigna `id` único (ASCII, minúsculas, guiones), fecha ISO, año, jugador, iniciales, club, país del club, competición, ámbito y lectura editorial. Añade hechos, contexto, consecuencias, límites, dimensión y propuesta formativa. Conserva exactamente los nombres de campos. El campo `formacion` es un arreglo de cuatro valores: título de dimensión, explicación, ejercicio y referencias de apoyo. No inventes cifras ni motivaciones.
2. Añade referencias a `fuentes` con ID único, medio, tipo, fecha, título, URL HTTPS y nota; asocia los IDs en `refs`. Busca fuentes primarias y contrastes independientes. Marca `revision_estado` y `revision` con el alcance real del cotejo.
3. Las imágenes se generan como SVG editorial automáticamente. Para añadir una foto autorizada, guárdala en `assets/` (crea la carpeta), define `image` como ruta relativa `assets/archivo.webp`, `license`, `attribution` y `image_verified: true` **solo después** de comprobar la licencia y permiso. No uses imágenes de prensa por defecto ni hotlinking. La app no admite imágenes remotas; `fuente_visual` es un enlace documental, no una imagen embebida.
4. Ejecuta `python sincronizar.py`. No edites datos.js por separado. Actualiza el índice HTML de expedientes, descripción, JSON-LD Dataset, fechas y cifras estáticas de respaldo si añades casos; las cinco cifras principales se calculan automáticamente en JS. Revisa los escenarios de quiz si modificas sus casos de referencia.
5. Prueba búsqueda, filtros, hash, enlaces, fuente y tarjeta. Sube ambos archivos de datos en el mismo commit y documenta rectificaciones.

## 5. Política editorial y privacidad
No se trata de una muestra representativa ni de una explicación causal basada en nacionalidad. Los rótulos Magia/Caos describen una acción, no a una persona. El simulador y el cuestionario son educativos, no diagnósticos. Las fichas conservan la distinción entre hechos atribuidos a fuentes y lectura editorial. No se incluyen rastreadores, cookies propias, scripts o fuentes tipográficas externos. Solo se conserva el conjunto de guardados en localStorage (clave `lt5-saved`, mantenida para compatibilidad); si no está disponible, funciona en memoria. Las opciones de compartir y referencias abren servicios externos bajo sus propias políticas. No hay service worker ni afirmación de instalación PWA completa: manifest e iconos están preparados para alojar el sitio.

## 6. Validación
Consulta `INFORME.md` y `pruebas.json`. Las pruebas se hicieron con el HTML integrado en Chromium debido a las restricciones de navegación del entorno. La URL pública, Lighthouse y persistencia entre sesiones deben verificarse después del despliegue.
