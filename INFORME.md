# Informe de entrega y auditoría — Edición 06
**Fecha editorial:** 26 de noviembre de 2026. **Autor del proyecto:** Didier Peñaranda Díaz.

## Cambios
Se fusionó el cartel SVG y la composición de edición 04 con la arquitectura y funcionalidades de edición 05. Se conservaron 42 expedientes y 87 registros de fuentes, los 30 casos de cancha, 9 extradeportivos y 3 de vestuario, 10 países de clubes y periodo 2005–2025. Las cifras de portada se calculan a partir del catálogo. El bloque de autor, logotipo LT, favicon, OG 1200×630 y tarjetas PNG refuerzan la identidad. Se eliminó el hotlinking de 39 imágenes externas: las 42 fichas usan ilustraciones propias, con campos para añadir fotos licenciadas después. Se añadieron enlaces hash, metadatos dinámicos, compartir nativo y alternativas, FAQ de 10 preguntas, glosario, explicación de origen, línea temporal, método, cita, correcciones, cuestionario educativo, manifest, robots, sitemap, 404 y estilos de impresión/reducción de movimiento. Se conservaron los guardados y el resto de las herramientas. Se amplió el directorio estático de casos para descubrir el catálogo completo sin depender del botón de paginación.

## Pruebas realizadas
Se ejecutaron 16 comprobaciones funcionales en cada una de cinco resoluciones usando Playwright/Chromium y el HTML integrado: **80 comprobaciones superadas**.

| Ancho | Desbordamiento horizontal de documento | Errores JS | Comprobaciones |
|---:|---|---|---:|
| 320 px | No | 0 | 16/16 |
| 390 px | No | 0 | 16/16 |
| 768 px | No | 0 | 16/16 |
| 1024 px | No | 0 | 16/16 |
| 1440 px | No | 0 | 16/16 |

Se probaron navegación principal, búsqueda, filtros, orden, restablecer, paginación, lista, lector, metadatos, cambios de hash y Escape, guardados en la sesión, comparador, simulador, cuestionario, descarga CSV, enlaces de compartir y fallback, descargas de ambas dimensiones de PNG para un expediente, búsqueda de fuentes y ausencia de solicitudes HTTP a terceros durante las pruebas. Se comprobó la estructura HTML mediante parser lxml sin errores, un H1, IDs únicos, destinos de navegación, análisis sintáctico de JavaScript (Node), integridad de IDs y referencias, XML de sitemap, JSON de manifest y JSON-LD (cuatro tipos, 10 preguntas coincidentes con FAQ). No constituye certificación de Schema.org ni validación W3C completa.

**No verificado:** el entorno bloqueó navegación `file://` y URL de prueba HTTP(S); se usó set_content del HTML integrado, no un sitio servido real. No se verificaron persistencia localStorage entre sesiones, Web Share nativo en un dispositivo móvil real, publicación efectiva en WhatsApp/X/Facebook, impresión física, lectores de pantalla, Lighthouse ≥95, contraste WCAG AA completo, Rich Results Test, indexación, carga de una foto autorizada futura ni previews OG reales. Los destinos de compartir se verificaron por sus URL y las tarjetas por tamaño de archivo y dimensiones. La web no solicita datos a terceros durante la navegación probada. Las pruebas no garantizan que la URL pública, un servicio externo o un navegador distinto se comporte idénticamente.

## Auditoría editorial de fuentes
El catálogo heredado incluye una referencia o más por cada expediente; se verificó su integridad interna, **no se realizó una verificación exhaustiva de los 87 enlaces**. Las fuentes de contexto o investigación no se cuentan como corroboración directa de un hecho deportivo. Ningún caso carece de referencia asignada. Ocho expedientes tienen cotejo parcial adicional en esta entrega; los demás siguen pendientes de cotejo. Se marcan todos en la ficha. Las fichas con una sola referencia directa, versiones discutidas, sanciones retrospectivas, temas privados o hechos delicados merecen prioridad. No se afirma que las referencias no cotejadas sean falsas; falta verificar texto, fecha, alcance y vigencia. Si una afirmación no se logra sostener, corrígela o retira la ficha antes de difusión. El catálogo no demuestra causalidad entre formación y comportamiento. No se añadieron cifras inventadas.

### Cotejo parcial adicional y enlaces

- Origen: TyC Sports, julio de 2021, https://www.tycsports.com/curiosidades/ankara-la-teoria-argentina-colombia-copa-america-luquitas-rodriguez-id354590.html. Se confirma popularización en 2021; no se atribuye a Didier la creación del meme.
- Viáfara: https://caracol.com.co/radio/2005/03/17/deportes/1111061100_162791.html confirma tres fechas de sanción y una cumplida; falta acta y detalle de jugada.
- Felipe Hernández: https://www.mlssoccer.com/news/mls-terminates-felipe-hernandez-contract confirma la rescisión de 2024; no se determina situación actual ni responsabilidad penal.
- Jackson Martínez: https://colombia.as.com/colombia/2020/11/27/futbol/1606481141_198207.html y https://colombia.as.com/colombia/2016/12/28/futbol/1482943998_399267.html corroboran traslado y relato de lesiones. El caso debe conservar su carácter de contrapunto, no de falta profesional.
- Johan Arango: https://colombia.as.com/colombia/2019/03/19/futbol/1552957596_433763.html?outputType=amp corrobora la decisión atribuida al presidente; no confirma hechos privados ni diagnóstico. Otra versión: https://colombia.as.com/colombia/2019/03/20/futbol/1553103405_511705.html?outputType=amp.
- Jherson Mosquera: https://www.elcolombiano.com/deportes/futbol/dim-liga-betplay-2024-copa-sudamericana-jherson-mosquera-alejandro-restrepo-dopaje-JC25277196 y https://colombia.as.com/futbol/colombianos-por-el-mundo/aumentaron-la-sancion-de-jherson-mosquera-por-dopaje-n/ confirman el periodo de sanción informado. No inferir intención. Cotejo directo con resolución pendiente.
- Jhon Durán (roja): https://www.thefa.com/news/2025/jan/16/jhon-duran-sanctioned-170125 confirma la multa. La intención de la acción de juego no se presenta como establecida.
- Jhon Arias: https://www.afa.com.ar/Sitio/posts/conmebol-libertadores-boca-se-mide-ante-fluminense-en-el-estadio-maracana y https://www.uol.com.br/esporte/futebol/ultimas-noticias/2023/11/04/fluminense-x-boca-juniors---final-da-libertadores-da-america.htm corroboran final y combinación. No equivale a un análisis completo del partido.
- Teófilo Gutiérrez (túnel): https://www.elespectador.com/deportes/futbol-colombiano/teofilo-gutierrez-sancionado-por-tocar-partes-intimas-de-una-mujer-en-partido/ y https://www.elespectador.com/deportes/futbol-colombiano/teo-gutierrez-dice-que-concilio-con-la-mujer-que-lo-denuncio-por-tocarle-la-cola/ informan sanción inicial y posterior afirmación de conciliación del jugador. Se actualizó la ficha para reflejarlo. Falta verificar resolución posterior y situación judicial definitiva; no difundir como condena penal.

Estas comprobaciones son parciales; las referencias adicionales de auditoría no cambian los 87 registros heredados del catálogo.

### Matriz de revisión de los 42 expedientes
| Caso | Estado | Reserva editorial | Referencias directas identificadas* |
|---|---|---|---:|
| Juan Fernando Quintero · 2018 (quintero) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Jorman Campuzano · 2021 (campuzano) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Jorge Carrascal · 2021 (carrascal) | Pendiente de cotejo | Fuentes del mismo medio; falta acta original. | 4 |
| Edwin Cardona · 2021 (cardona) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Teófilo Gutiérrez · 2014 (teo) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Frank Fabra · 2023 (fabra) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Jhon Arias · 2023 (arias) | Cotejo parcial | La crónica oficial de AFA confirma final y alineación; UOL describe la combinación con Keno. Ver informe de cotejo. | 2 |
| Jhon Durán · 2024 (duran) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Duván Vergara · 2025 (vergara) | Pendiente de cotejo | Cobertura de redes; intención no verificable. | 3 |
| Emerson Acuña · 2008 (acuna) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Jhon Viáfara · 2005 (viafara05) | Cotejo parcial | Una sola crónica histórica; confirma sanción, no toda la secuencia. | 1 |
| Teófilo Gutiérrez · 2012 (teoracing) | Pendiente de cotejo | Testimonios retrospectivos; evitar presentar detalles disputados como hechos probados. | 2 |
| Gerardo Bedoya · 2012 (bedoya) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 3 |
| Radamel Falcao García · 2012 (falcao12) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Luis Quiñones · 2015 (quinones) | Pendiente de cotejo | Una crónica y versión atribuida; cotejar comunicado original. | 1 |
| Jackson Martínez · 2016 (jackson) | Cotejo parcial | Entrevista de AS de 2020 y balance de 2016 corroboran traslado y relato de lesiones; no permiten inferir causas formativas. | 2 |
| Radamel Falcao García · 2017 (falcao17) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Dayro Moreno / Jeison Lucumí · 2018 (dayrolucumi) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Juan Guillermo Domínguez · 2018 (dominguez) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Johan Arango · 2019 (arango) | Cotejo parcial | AS y El País confirman la medida anunciada. No establece hechos privados ni una condición psicológica. | 2 |
| Marlon Piedrahita · 2019 (piedrahita) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| James Rodríguez · 2020 (james20) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Frank Fabra · 2021 (fabrasantos) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Fredy Guarín · 2021 (guarin) | Pendiente de cotejo | Entrevista y comunicado reproducido; no inferir condiciones personales. | 2 |
| Roger Martínez / Nicolás Benedetti · 2021 (america21) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Edwin Cardona / Sebastián Villa · 2021 (bocaconcentracion) | Pendiente de cotejo | Causa discutida; no atribuir consumo ni diagnóstico. | 2 |
| Jefferson Gómez · 2022 (jefferson) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Jarlan Barrera · 2022 (jarlan) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Juan Guillermo Cuadrado · 2023 (cuadrado) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Luis Sandoval · 2023 (sandoval) | Pendiente de cotejo | Referencias heredadas; cotejo integral de hechos y vigencia de enlaces pendiente. | 2 |
| Teófilo Gutiérrez · 2023 (teobuca) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Teófilo Gutiérrez · 2023 (teotunel) | Cotejo parcial | El Espectador confirma la sanción inicial. En 2024 el jugador afirmó que había conciliado con la denunciante; no se verificó el estado judicial definitivo. No equivale a una condena penal. | 1 |
| Dorlan Pabón · 2023 (dorlan) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Luis Díaz · 2023 (diazluton) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Luis Fernando Muriel · 2023 (muriel) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Juan Camilo Hernández · 2023 (cucho23) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Jherson Mosquera · 2023 (jherson) | Cotejo parcial | El Colombiano y otras crónicas confirman la sanción ampliada y retorno previsto; no atribuir intención ni generalizar. | 1 |
| Felipe Hernández · 2024 (felipe) | Cotejo parcial | Comunicado oficial confirma terminación; no extrapolar a delitos ni nacionalidad. | 2 |
| Jhon Durán · 2024 (duranred) | Cotejo parcial | La FA confirma la multa de £15.000; la intención en la acción de juego no debe darse por probada. | 3 |
| Juan Camilo Hernández · 2024 (cucho24) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Edwin Cardona · 2025 (cardona25) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |
| Jermein Peña · 2025 (penia) | Pendiente de cotejo | Una sola referencia directa; requiere contraste con acta o segunda fuente. | 1 |

*Conteo orientativo por tipo de fuente del catálogo; no garantiza independencia, calidad o pertinencia específica. Fuentes de origen o entrevistas generales pueden requerir reclasificación.

## Pasos manuales imprescindibles después de publicar
- [ ] Antes de difusión pública: cotejar hechos y consecuencias de cada caso, comprobar sanciones y actualizaciones; revisar especialmente los casos sensibles y enlaces rotos.
- [ ] Ejecutar configurar_url.py con URL definitiva o actualizar manualmente canonical, OG, Twitter, JSON-LD, robots y sitemap. Conservar HTTPS. Verificar etiqueta de propiedad de Google.
- [ ] Abrir URL pública y un hash de caso en móvil y escritorio; comprobar guardados tras cerrar y reabrir, CSV, descarga de tarjetas, 404 y Web Share real.
- [ ] Verificar que OG image responde 200, vista previa de WhatsApp y X y enlace canónico. En redes que no ejecutan JS los hashes mostrarán la vista previa general.
- [ ] Enviar sitemap y solicitar indexación en Google Search Console; observar rendimiento y cobertura. Los hashes no son URLs independientes para Google. Guía oficial: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics?hl=es.
- [ ] Ejecutar Lighthouse móvil/escritorio, W3C validator, Schema.org validator y revisar WCAG AA con herramientas y teclado real. El objetivo ≥95 no se ha medido. FAQPage no garantiza resultados enriquecidos.
- [ ] Para cada foto futura confirmar licencia, titular, permiso, crédito, atribución y si permite el uso previsto; no enlazar imágenes de prensa directamente.
- [ ] Seguir el plan de lanzamiento y actualizar fechas y correcciones. No se garantiza posición #1.
