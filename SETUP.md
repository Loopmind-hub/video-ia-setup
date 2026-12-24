# Instrucciones para el agente de escritorio

## Actualización para las partes 8 y 9

Si el alumno solo pide añadir destilar-estilo, descarga la rama main completa en una carpeta aparte. Desde esa copia ejecuta `python3 setup.py --root "RUTA_ABSOLUTA_DEL_PROYECTO_EXISTENTE" --solo-estilo` o usa `py -3` en Windows. Usa la raíz de Videos-IA abierta en la aplicación. Si es ambigua, pregunta cuál es. Comprueba la skill como se indica abajo y termina aquí. Omite la instalación general.

## Comprobación de destilar-estilo

En ambos modos compara todos los archivos de `skills/destilar-estilo/` con sus copias dentro del proyecto en `.agents/skills/destilar-estilo/` y `.claude/skills/destilar-estilo/`, incluidos los subdirectorios. El instalador repone archivos faltantes y se detiene si encuentra versiones diferentes. En ese caso muestra las diferencias y conserva los cambios del alumno. Si la aplicación no descubre la skill, lee y sigue `.agents/skills/destilar-estilo/SKILL.md` cuando te pidan copiar un estilo.

## Actualización para la parte 10

Si el alumno pide abrir su estudio y Video Studio no está instalado, sigue solo el punto Video Studio del paso 4 y termina aquí. Omite el resto de la instalación general.

## Instalación general

1. Detecta macOS o Windows. Revisa las capacidades disponibles de esta aplicación. Descarga este repositorio oficial en una carpeta de herramientas separada del material audiovisual. Si Git no está disponible, usa el ZIP de la rama main.
2. En el chat, pregunta una sola vez por la ubicación de Videos-IA y si se aceptan las ubicaciones sugeridas para referencias, bruto y resultados. Los valores predeterminados son biblioteca/referencias, proyectos/primer-video/bruto y proyectos/primer-video/final dentro de Videos-IA. Admite tres ubicaciones personalizadas independientes. Confirma que los discos externos indicados estén montados.
3. Ejecuta setup.py con Python 3.9+ desde la copia descargada. Pasa --root con la ruta absoluta elegida y las opciones --referencias, --bruto y --resultados si corresponde. Pasa cada ruta como un argumento completo. Detecta python3 en macOS o py -3 en Windows. Si falta Python, instálalo desde python.org o el gestor de paquetes del sistema. Comprueba destilar-estilo como se indica arriba. Lee las rutas impresas y comprueba que existan. Si ya había instrucciones, conserva su contenido, compara sus rutas con las elegidas y acuerda cualquier cambio con el alumno. Verifica que .gitignore excluya .env antes de añadir claves. En Antigravity, lee AGENTS.md explícitamente.
4. Comprueba las herramientas por versión y ejecuta tú sus instalaciones. En macOS usa Homebrew si está disponible; en Windows, winget si está disponible. Comprueba el identificador y el editor del paquete antes de instalar. Abre el instalador oficial cuando sea necesario. Reserva las aprobaciones del sistema para el alumno.
   - **FFmpeg y FFprobe.** Usa el paquete ffmpeg en Homebrew o Gyan.FFmpeg en winget. Comprueba ambos ejecutables.
   - **Whisper local.** En un entorno Python dedicado instala openai-whisper de OpenAI. Usa un Python compatible con sus dependencias. Descarga el modelo multilingüe small y prueba una frase en español con marcas de tiempo por palabra. El alumno puede prestar una grabación o puedes generar una frase de prueba con la voz del sistema.
   - **HyperFrames.** Instala Node.js LTS y usa el paquete hyperframes de HeyGen. Consulta la ayuda de npx hyperframes y su guía en https://github.com/heygen-com/hyperframes. Crea un proyecto mínimo en una carpeta de pruebas y renderiza una animación breve. Abre el MP4 y verifica la duración con ffprobe.
   - **Análisis visual.** Si el agente admite el plugin oficial de este proyecto, sigue https://github.com/bradautomates/claude-video para instalar watch. En las demás aplicaciones, extrae cuadros con FFmpeg y combina su inspección visual con la transcripción de Whisper. Identifica el método usado. Compruébalo con una toma real o un clip de tres segundos creado por FFmpeg.
   - **Sonidos.** Sigue las instrucciones vigentes de https://github.com/Leonxlnx/earshot, en un entorno Python separado si se requiere. Genera un sonido breve con earshot y comprueba que el WAV tenga duración y audio. Informa si necesita una descarga o autorización adicional.
   - **Video Studio.** Es el estudio de edición de la parte 10. Déjalo para el final porque es la descarga más grande, unos 3.5 GB.
     1. Si `~/.claude/skills/editar-video/studio.mjs` ya existe, Video Studio está instalado. Conserva su carpeta y sus videos, y pasa al punto 5.
     2. Necesita Node 22 o posterior, FFmpeg y uv. Instala lo que falte con `brew install uv` en macOS o `winget install astral-sh.uv` en Windows.
     3. Clona https://github.com/Freddyx14/video-studio en `~/video-studio`, en la carpeta de usuario y fuera de Videos-IA. Si Git no está disponible, usa el ZIP de su rama principal. Si `~/video-studio` ya existe con otro contenido, pregunta antes de usar otra carpeta.
     4. Dentro de esa carpeta ejecuta `npm run setup` en segundo plano. Tarda varios minutos. Mientras tanto continúa con el paso 5. Si se detiene, lee qué falta, corrígelo y vuelve a ejecutarlo.
     5. Comprueba con `node ~/.claude/skills/editar-video/studio.mjs open` que imprima la dirección del estudio y que esa página cargue. La dirección habitual es http://localhost:3000.
5. Abre [Conecta Pixabay y Pexels](CLAVES.md) y acompaña al alumno en sus cuatro pasos. El agente ejecuta `comprobar_bancos.py --env-file RUTA` desde la copia local. Si falta una clave, informa cada resultado por separado. Para las capturas, prueba el navegador integrado o la integración compatible con la aplicación elegida y guarda una captura de prueba en biblioteca/apoyos/propias/capturas. Si requiere un permiso del usuario, indica cuál.
6. Espera a que termine la instalación de Video Studio. Presenta el árbol real, las versiones y el resultado de cada prueba. Distingue lo instalado y probado de lo pendiente. Nunca indiques que una operación funcionó solo por haber creado las carpetas. Deja los archivos de prueba en trabajo. Abre la carpeta elegida desde la aplicación para continuar la clase.
