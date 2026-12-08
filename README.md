# Higher or Lower: Taylor's Version

Juego fan no oficial, autónomo, sin API, cuentas, audio ni imágenes externas. Interfaz en español.

## Jugar
Descomprime el ZIP completo y abre `index.html` con Chrome, Edge o Safari. No requiere instalar nada. Los archivos JS clásicos se cargan localmente, sin fetch ni módulos. Si el navegador bloquea archivos locales o no permite localStorage en `file://`, ejecuta `python -m http.server 8000` desde esta carpeta y abre `http://localhost:8000`. Los récords dependen del navegador y origen; si el almacenamiento está bloqueado, solo duran la sesión. En GitHub Pages, sube el contenido de esta carpeta a la raíz del repositorio y activa Pages para esa rama.

Selecciona modalidad, pulsa Higher/Lower (o flechas ↑/↓). Cada acierto suma uno; un error termina la partida. Se guarda cada partida iniciada, incluso si se abandona, y cada acierto inmediatamente. No se repiten canciones; si no quedan enfrentamientos válidos, se celebra el fin del catálogo.

## Actualización
El archivo recibido es CSV, no Excel. Se conserva íntegro en `data/source.csv`. Sustituye el CSV con las mismas columnas y ejecuta `python tools/convert_excel.py`. También admite XLSX con encabezados idénticos en la primera fila: `python -m pip install openpyxl` y `python tools/convert_excel.py archivo.xlsx`. El conversor valida enteros, ausencias, sumas y duplicados; falla explícitamente ante conflictos. `data/songs.js` es la base offline. Revisa los límites de `js/config.js` si cambian las distribuciones. No se necesitan Python ni Node para jugar.

## Auditoría de datos
Fecha indicada por el archivo: 2026-12-07. No se han verificado cifras frente a Spotify ni añadido estimaciones. Hay 279 títulos distintos, 273 utilizables, 72 con ambas cifras, 173 solo original, 28 solo Taylor's Version, 6 sin ninguna cifra. 26 registros From The Vault. No hay títulos duplicados (ignorando mayúsculas y normalización Unicode) ni discrepancias en las sumas. Los seis registros sin cifras permanecen en la base, excluidos de las partidas. Los campos ausentes son null, no cero.

Las cifras se conservan exactamente: Bad Blood incluye Kendrick Lamar, Snow on the Beach incluye More Lana Del Rey, Teardrops on My Guitar incluye remix de radio y pop version. No es posible desagregar esos tres registros con el archivo recibido. The Story of Us tiene un homónimo no sumado de 55.247.425; Ronan y Eyes Open no tienen cifra original; Sweeter Than Fiction no tiene cifra regrabada. Se usan las cifras disponibles y se conservan las notas (tooltip en tarjetas). All Too Well (10 Minute Version) es independiente. Las colaboraciones y sencillos del CSV se conservan. Se infiere el nombre del álbum regrabado a partir del álbum indicado; Safe & Sound y Eyes Open se muestran bajo Red (Taylor’s Version), edición especial. La modalidad Combined representa la suma seleccionada por el CSV, no todas las grabaciones posibles de Spotify.

### Distribución y grupos
Cifras en millones; límites inferiores incluidos en el grupo superior.

|Modo|N|min|mediana|max|5 cortes|G1/G2/G3/G4/G5/G6|
|---|---:|---:|---:|---:|---|---|
|Original|245|4,582|278,375|3554,306|70/170/280/400/770|42/38/44/41/39/41|
|Taylor|100|51,082|156,972|1324,280|90/130/160/230/430|16/19/17/15/16/17|
|Combined|273|4,582|305,725|3554,306|130/220/310/430/750|47/46/46/44/45/45|

Los intervalos propuestos inicialmente producían Original 1/27/25/80/86/26, Taylor 0/0/20/53/23/4, Combined 1/11/20/98/114/29. Se usan sextiles aproximados redondeados para equilibrar tamaños sin alterar la matriz pedida. Se elige primero distancia renormalizada, luego grupo equiprobable y finalmente canción equiprobable. La dificultad se mide por distancia de grupos, no por una predicción de acierto humano. Los grupos extremos no siempre son posibles desde la referencia actual; las probabilidades observadas agregadas no son idénticas a la matriz debido a esta renormalización.

## Pruebas
`node tests/test_game.js` verifica 300 recorridos completos (100 por modalidad), bloqueo de dobles respuestas, sumas, ausencia de repetición/empate, final por agotamiento y 216.000 selecciones simuladas (12.000 por tramo y modalidad). Resultados en `tests/simulation.txt`. La distancia media pasa de 2,72–2,77 al inicio a 0,60–0,61 con racha 25. Las distancias 0 y 5 siguen apareciendo.

La prueba de navegador `tests/browser_test.py` requiere Playwright, Chromium y servidor local en puerto 8765. En el entorno de creación una política del navegador bloqueó tanto file:// como HTTP local (ERR_BLOCKED_BY_ADMINISTRATOR), por lo que no se pudo completar la comprobación real de interfaz, persistencia tras recarga ni compatibilidad Safari/Edge. El diseño usa CSS responsive y se han comprobado las sintaxis JS. No se afirma que se hayan ejecutado pruebas visuales exitosas.

## Estructura
`index.html`, `css/styles.css`, `js/app.js` (interfaz), `js/game.js` (estado), `js/difficulty.js` (selección), `js/config.js` (grupos, matriz y tiempos), `js/storage.js`, `data/`, `tools/`, `tests/`. Gráficos originales mediante CSS, sin recursos externos.
