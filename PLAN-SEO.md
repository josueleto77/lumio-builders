# Plan SEO — Lumio Builders (Roofing · HVAC · Solar)

Dominio: **www.lumiobuilders.com** · Sitio en inglés · 29 páginas indexables

## 1. Objetivo
Que Lumio Builders aparezca en Google (búsqueda normal + Google Maps / "Map Pack") cuando alguien en su zona busca roofing, HVAC o solar. El 70–80 % de los clientes de estos servicios vienen de **búsquedas locales** ("roofer near me", "AC repair + ciudad"), así que la prioridad es: **1) Google Business Profile, 2) páginas de servicio con la ciudad, 3) reseñas, 4) blog.**

## 2. Estructura del sitio (silos de palabras clave)
Cada servicio tiene una página principal ("pilar") y subpáginas que atacan una búsqueda concreta. El blog enlaza hacia ellas.

| Silo | Página | Palabras clave principales |
|---|---|---|
| Roofing | /roofing/ | roofing contractor, roofers near me, roofing company |
| | /roofing/roof-replacement/ | roof replacement, new roof, roof replacement cost |
| | /roofing/roof-repair/ | roof repair, roof leak repair, emergency roof repair |
| | /roofing/storm-damage/ | storm damage roof repair, hail damage, roof insurance claim |
| HVAC | /hvac/ | HVAC company, HVAC contractor near me, heating and air |
| | /hvac/ac-installation/ | AC installation, AC replacement, new AC unit |
| | /hvac/ac-repair/ | AC repair, AC not cooling, air conditioner repair |
| | /hvac/heat-pumps/ | heat pump installation, mini split installation |
| Solar | /solar/ | solar panel installation, solar installers near me, solar company |
| | /solar/solar-panel-installation/ | residential solar, solar panels for home, Massive solar installer |
| | /solar/solar-battery-storage/ | solar battery, home battery backup |
| | /solar/solar-and-roofing/ | new roof before solar, roof and solar company |
| Marca | /massive-installer-partner/ | Massive installer partner, Massive solar |

Además: /about/ (licencias), /reviews/ (5 estrellas Google), /service-areas/, /contact/, /blog/ + 9 artículos.

**Todas las páginas** tienen el mismo formulario sencillo (nombre, teléfono, email, ZIP, servicio, consentimiento). Llega a Netlify Forms con un campo oculto `page` que dice desde qué página llegó el cliente.

## 3. SEO técnico (ya hecho)
- Título y meta descripción únicos por página, con la palabra clave al inicio y la ciudad automáticamente cuando se configure.
- Un solo H1 por página, encabezados H2/H3 con keywords, migas de pan (breadcrumbs).
- Datos estructurados (schema.org): `RoofingContractor` + `HVACBusiness`, `Service`, `FAQPage`, `BreadcrumbList`, `BlogPosting`, `WebSite`, licencias (`hasCredential`) y Massive (`memberOf`).
- sitemap.xml, robots.txt, canonical, Open Graph (imagen para compartir en Facebook/WhatsApp), favicon, manifest, `llms.txt` (para ChatGPT/AI search).
- Redirección lumiobuilders.com → www.lumiobuilders.com (301), cabeceras de seguridad y caché.
- Sitio estático muy rápido, imágenes WebP con lazy-load, adaptado a móvil, botón "Call now" en móvil.
- Enlazado interno: cada blog → página de servicio; cada servicio → servicios relacionados; Roofing ↔ Solar (venta cruzada).

## 4. Lo que falta para posicionar (por orden de impacto)

### Semana 1 — imprescindible
1. **Darme los datos reales**: teléfono, email, ciudad/estado, ciudades que cubren, números de licencia, link de reseñas de Google. Con la ciudad, todos los títulos pasan a "Roof Replacement in [Ciudad], [Estado]".
2. **Publicar en Netlify y conectar el dominio** (DNS en Namecheap).
3. **Google Search Console**: verificar el dominio y enviar `https://www.lumiobuilders.com/sitemap.xml`.
4. **Google Business Profile** (lo más importante para Maps):
   - Categoría principal: *Roofing contractor*. Secundarias: *HVAC contractor*, *Air conditioning contractor*, *Solar energy equipment supplier* / *Solar energy contractor*.
   - Mismo nombre, dirección y teléfono (NAP) que la web, exactamente igual.
   - Añadir cada servicio, área de servicio, horario, fotos reales de trabajos (mínimo 20) y el link a la web.
5. **Google Analytics 4**: me das el ID (G-XXXX) y lo activo; el formulario ya envía el evento `generate_lead`.

### Mes 1
6. **Reseñas**: pedir reseña a cada cliente terminado (link directo de Google por SMS). Meta: 4–8 reseñas nuevas al mes que mencionen el servicio y la ciudad ("new roof in…", "AC repair…"). Responder a todas.
7. **Citaciones (NAP)**: Bing Places, Apple Business Connect, Yelp, BBB, Angi, HomeAdvisor, Nextdoor, Facebook, cámara de comercio local. Mismo nombre/teléfono/dirección en todas.
8. **Fotos reales** de HVAC y solar (ahora hay ilustraciones). Las fotos reales de trabajos ayudan mucho a la conversión.
9. **Massive**: pedir a Massive que los liste en su página de instaladores con link a lumiobuilders.com (backlink de calidad).

### Meses 2–6
10. **Páginas de ciudad**: una por cada ciudad principal (ej. /roofing/[ciudad]/), con contenido único (no copiar y cambiar el nombre). Empezar por las 3–5 ciudades con más trabajos.
11. **Blog: 2 artículos al mes**, alternando servicios. Temas siguientes:
    - Roofing: "Metal roof vs shingles", "How long does a roof last in [estado]", "Hurricane/wind roof requirements in [estado]", "Signs of hail damage".
    - HVAC: "Best SEER2 rating for [estado]", "Why is my AC leaking water", "AC replacement cost factors", "Mini split vs central air".
    - Solar: "How net metering works with [utility local]", "Solar lease vs loan vs cash", "How many solar panels do I need", "Solar + heat pump savings".
12. **Backlinks locales**: patrocinar un equipo/evento local, proveedores (fabricantes de tejas, marcas de HVAC → "find a contractor"), noticias locales.
13. **Google Posts** semanales en el perfil de Google (ofertas, trabajos terminados).

## 5. Cómo medir
- Search Console: impresiones y clics por keyword y página (revisar mensual).
- Google Business Profile: llamadas, solicitudes de ruta, clics a la web.
- Netlify Forms + GA4: número de leads por página/servicio (campo `page`).
- Meta a 6 meses: top 3 en Maps para "roofer/HVAC/solar + ciudad" y 30+ leads orgánicos al mes (depende de la competencia del mercado).

## 6. Advertencias honestas
- **Reseñas**: no se pueden inventar ni copiar testimonios; la FTC multa hasta ~$51,744 por infracción. La web dice "5-star reviews on Google" y enlaza a Google — asegúrense de que el perfil realmente muestre 5.0.
- **Incentivos solares**: el crédito federal 25D para sistemas comprados por el propietario terminó para sistemas instalados después del 31/12/2025. El sitio lo explica con prudencia; no prometer "30 % tax credit".
- **Licencias**: muchos estados exigen mostrar el número de licencia en publicidad; ponerlos en `build.py` (CONFIG → licenses).
