# Whisper-Wonder (W-W)

Tienda de tecnología en un solo archivo (`index.html`).

## Publicar en GitHub Pages
1. Crea un repositorio nuevo en GitHub (público, para que Pages sea gratis) y sube el contenido de esta carpeta.
2. Ve a **Settings > Pages**, elige **Deploy from a branch**, rama `main` y carpeta `/ (root)`, y guarda.
3. En unos minutos tu tienda estará en `https://TU-USUARIO.github.io/NOMBRE-DEL-REPOSITORIO/`.

## Configurar (entra como administrador > Administración > Ajustes)
- **Dirección pública del sitio:** pega la dirección de arriba. Se usa en el enlace de verificación del correo.
- **WhatsApp de atención:** código de país y número, para el botón de cotizar.
- **Correo de verificación (EmailJS):** crea una cuenta en emailjs.com, conecta tu correo y una plantilla que use `{{to_email}}`, `{{to_name}}` y `{{verify_link}}`. Pega el Service ID, Template ID y Public Key.
- **Base de datos en GitHub:** escribe propietario, repositorio, rama y ruta (`data/usuarios.json`). Crea un token (Settings > Developer settings > Fine-grained tokens) con permiso *Contents: Read and write* solo para ese repositorio.

## Importante
- Si el repositorio del sitio es público, `data/usuarios.json` también lo será (correos, celulares y ciudades). Usa **otro repositorio privado** solo para los datos y escríbelo en Ajustes.
- El token se guarda solo en el navegador del administrador. No lo pongas en el código.
- Cuentas, pedidos, cotizaciones y reseñas se guardan en el navegador de cada persona. Para verlos todos en un solo lugar hace falta una base de datos en la nube (por ejemplo Supabase o Firebase).
