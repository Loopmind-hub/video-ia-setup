# Conecta Pixabay y Pexels desde tu aplicación

Con estas conexiones puedes pedir «busca una toma del mar» en el chat de tu proyecto. Cada servicio identifica tu cuenta con su propia clave. Durante una grabación, pausa la captura de pantalla antes de abrir las páginas de claves. Reanúdala cuando hayas cerrado las pestañas y el editor.

## 1. Prepara un lugar privado

Pega esto en Codex, Claude o Antigravity:

> Prepara el archivo local de claves para este proyecto y ábrelo en un editor de texto de mi computadora. Conserva las entradas existentes. Antes, verifica que la ubicación sea privada, que Git ignore .env y que nunca se haya agregado al historial. Si hay un problema, ayúdame a elegir una carpeta privada fuera del repositorio y de los servicios de sincronización. No leas su contenido en el chat. Dime cuando pueda pegar las claves.

El archivo `.env` es texto sin cifrar. Usa una carpeta de tu usuario fuera de iCloud Drive, OneDrive o Dropbox y establece permisos de acceso solo para ti (en Mac, modo 600; en Windows, revisa **Propiedades → Seguridad**). Si el proyecto usa Git, el agente verifica `git check-ignore`, `git ls-files` y el historial del archivo antes de guardar valores. Una regla en `.gitignore` por sí sola no protege un archivo que Git ya sigue. Si se publicó una clave real, pide su revocación al servicio.

El editor debe mostrar dos campos. Si uno falta, agrégalo en una línea nueva. Cada valor va justo después del signo igual, sin espacios ni comillas. Conserva la extensión `.env` al guardar.

```text
PIXABAY_API_KEY=
PEXELS_API_KEY=
```

## 2. Conecta Pixabay

1. Abre la [documentación oficial de Pixabay](https://pixabay.com/api/docs/). Pulsa **Log in** o **Join** y vuelve a esa página con tu sesión iniciada.
2. En **Search images → Parameters**, localiza la fila **key (required)**. Allí aparece la clave personal al iniciar sesión. La misma clave sirve para videos.
3. Selecciona solo la clave y cópiala. Vuelve al editor privado y pégala después de `PIXABAY_API_KEY=`. Guarda con **⌘S** en Mac o **Ctrl+S** en Windows.

## 3. Conecta Pexels

1. Abre la [página oficial de la API de Pexels](https://www.pexels.com/api/) e inicia sesión con la cuenta del proyecto.
2. **Si ya tienes clave**, abre el [panel de claves de tu cuenta](https://www.pexels.com/api/key/) con tu sesión iniciada. Busca tu API key y cópiala. Si no la encuentras, comprueba la cuenta e ingresa desde el enlace de [ayuda oficial de Pexels](https://help.pexels.com/hc/en-us/articles/900004904026-How-do-I-get-an-API-key).
3. **Si es tu primera vez**, revisa el aviso de la página. Pexels ha pausado la emisión de claves nuevas. Mientras siga vigente, deja vacío `PEXELS_API_KEY=` y continúa con Pixabay. Si se reanuda la emisión, usa el enlace de solicitud de la ayuda oficial y completa el formulario que muestre el servicio.
4. Si obtuviste clave, pégala después de `PEXELS_API_KEY=`. Guarda y cierra el archivo y las pestañas de claves. Copia un texto sin datos privados para reemplazar la última clave en el portapapeles; si usas historial de portapapeles, elimina también la entrada.

## 4. Haz una búsqueda real

Vuelve al chat y pega este mensaje. El agente ejecuta el comprobador del repositorio en tu equipo.

> Ejecuta comprobar_bancos.py con --env-file y la ruta del archivo privado que preparamos. Busca videos de «ocean» en cada banco y dime qué banco respondió, cuántos videos recibiste y el enlace público a un ejemplo. No abras .env en el chat ni muestres claves, cabeceras o direcciones de solicitud. Si un banco está pendiente, conserva el resultado del otro.

Abre el enlace de ejemplo y comprueba que muestra un video. «Conectado» significa que ese servicio devolvió videos. «Pendiente» indica que falta su clave. Si aparece HTTP 400, 401 o 403, revisa que pegaste la clave de esa cuenta en la línea correcta y guardaste el archivo. HTTP 429 indica que debes esperar a que se renueve la cuota.

Para las siguientes búsquedas, pide que el agente use la misma ubicación privada, conserve las atribuciones del proveedor y del autor y guarde solo las tomas que elijas.
