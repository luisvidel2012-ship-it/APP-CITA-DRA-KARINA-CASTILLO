# Landing · Dra. Karina Castillo (Ginecología y Medicina Reproductiva)

Sitio estático de una sola página, sin dependencias ni compilación. Marca aplicada desde el paquete de identidad (tokens, DM Serif Display, Nunito Sans, logo y hojas lavanda); estructura inspirada en Aurora Kit.

## Ver en local
    python3 -m http.server 4173   # abrir http://localhost:4173

## Completar antes de publicar
Edita `CONFIG` al final de `index.html`:
- `whatsapp`: solo dígitos con código de país (ej. `56912345678`). Con él, el formulario abre WhatsApp con el mensaje listo.
- `email`: correo de la consulta (respaldo). No se publica el correo personal del CV.
- `instagram`: opcional.
Si están vacíos, el formulario deja el mensaje listo para copiar.

## Publicar y compartir
1. Publica la carpeta tal cual (GitHub Pages, Netlify, Cloudflare Pages…).
2. Genera el QR con la URL final: `pip install segno && python3 scripts/generar-qr.py https://tu-url/`
3. Correo: `compartir/correo.html` es la plantilla de invitación (cambia `URL_LANDING`).

## Contenido
Todo el contenido profesional sale del CV. No se incluyen RUT, dirección, teléfonos ni correo personales. Revisar con la doctora: título público, sedes y horarios, y textos clínicos antes de publicar.
