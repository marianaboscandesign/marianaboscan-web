# Contenido adicional de las páginas de servicio: para quién es, entregables y una frase destacada.
# Las imágenes (opcionales) van en src/img/servicios/<clave>-hero.webp (4:5) y <clave>-banda.webp (16:7).

def _e(frase_es, frase_en, para_es, para_en, ent_es, ent_en):
    return dict(es=dict(frase=frase_es, para=para_es, entregables=ent_es), en=dict(frase=frase_en, para=para_en, entregables=ent_en))

EXTRA = {
 'branding': _e('Una marca clara se reconoce, se recuerda y se elige.', 'A clear brand gets recognized, remembered and chosen.',
  [('Marcas que empiezan', 'Necesitas una identidad profesional desde el primer día para que tu marca se tome en serio.'), ('Negocios que quieren renovarse', 'Tu marca ya existe, pero se ve desactualizada o inconsistente y quieres ordenarla.'), ('Agencias y equipos', 'Necesitas apoyo de diseño para identidades de marca, con criterio y entregas ordenadas.')],
  [('Brands getting started', 'You need a professional identity from day one so your brand is taken seriously.'), ('Businesses ready to refresh', 'Your brand exists, but it looks outdated or inconsistent and you want to bring order to it.'), ('Agencies and teams', 'You need design support for brand identities, with judgment and organized deliveries.')],
  ['Logo en versión principal, secundaria e isotipo', 'Archivos AI, SVG, PNG y PDF', 'Versiones a color, en negro y en blanco', 'Paleta de color y tipografías', 'Manual de marca en PDF'],
  ['Logo in primary, secondary and symbol versions', 'AI, SVG, PNG and PDF files', 'Full-color, black and white versions', 'Color palette and typefaces', 'Brand guidelines as a PDF']),
 'manual': _e('Una marca bien documentada se ve igual en todas partes.', 'A well-documented brand looks the same everywhere.',
  [('Marcas con varias personas diseñando', 'Quieres que todo el equipo use la marca con el mismo criterio.'), ('Marcas que van a crecer', 'Vas a trabajar con proveedores, agencias o nuevos canales y necesitas reglas claras.'), ('Identidades sin documentar', 'Ya tienes logo y colores, pero nada que explique cómo usarlos.')],
  [('Brands with several designers', 'You want the whole team to use the brand with the same judgment.'), ('Brands about to grow', 'You will work with vendors, agencies or new channels and need clear rules.'), ('Undocumented identities', 'You have a logo and colors, but nothing explaining how to use them.')],
  ['Manual de marca en PDF', 'Reglas de uso del logo, color y tipografía', 'Ejemplos de aplicación', 'Recursos de marca organizados', 'Versión editable si la necesitas'],
  ['Brand book as a PDF', 'Rules for logo, color and typography use', 'Application examples', 'Organized brand assets', 'Editable version if you need it']),
 'sistemas': _e('Un buen sistema hace que el diseño escale sin perder coherencia.', 'A good system lets design scale without losing consistency.',
  [('Productos digitales en crecimiento', 'Tu producto suma pantallas y necesitas que todo siga viéndose y funcionando igual.'), ('Equipos de diseño y desarrollo', 'Quieren un lenguaje común y menos retrabajo entre diseño y código.'), ('Marcas con muchos canales', 'Web, tienda, redes y piezas que deben mantener una misma identidad.')],
  [('Growing digital products', 'Your product keeps adding screens and everything must look and behave the same.'), ('Design and development teams', 'They want a shared language and less rework between design and code.'), ('Brands with many channels', 'Web, store, social and pieces that must keep one identity.')],
  ['Biblioteca de componentes en Figma', 'Tokens de color, tipografía y espaciado', 'Guía de uso y documentación', 'Revisión de accesibilidad (WCAG 2.1 AA)', 'Acompañamiento en la entrega a desarrollo'],
  ['Component library in Figma', 'Color, typography and spacing tokens', 'Usage guide and documentation', 'Accessibility review (WCAG 2.1 AA)', 'Support during handoff to development']),
 'web': _e('Un sitio claro explica quién eres y lleva a la acción.', 'A clear site explains who you are and leads to action.',
  [('Marcas que necesitan presencia web', 'Quieres un sitio profesional que explique lo que haces con claridad.'), ('Sitios que se ven desactualizados', 'Tu sitio funciona, pero ya no representa tu marca y no convierte como debería.'), ('Campañas y lanzamientos', 'Necesitas una landing page enfocada en una sola acción.')],
  [('Brands that need a web presence', 'You want a professional site that explains what you do clearly.'), ('Outdated websites', 'Your site works, but no longer represents your brand and does not convert as it should.'), ('Campaigns and launches', 'You need a landing page focused on a single action.')],
  ['Diseño en Figma para escritorio y móvil', 'Sitio publicado (si incluye desarrollo)', 'Páginas clave y formulario de contacto', 'Accesibilidad y buenas prácticas de SEO', 'Guía básica para editar el contenido'],
  ['Figma design for desktop and mobile', 'Published site (if build is included)', 'Key pages and contact form', 'Accessibility and SEO best practices', 'Basic guide to edit the content']),
 'tiendas': _e('Una tienda clara convierte visitas en compras.', 'A clear store turns visits into purchases.',
  [('Marcas que empiezan a vender online', 'Quieres lanzar tu primera tienda con una base bien diseñada y fácil de administrar.'), ('Tiendas que no convierten', 'Recibes visitas, pero poca gente compra. Revisamos estructura y diseño para facilitar la compra.'), ('Catálogos que crecen', 'Necesitas colecciones, páginas y una navegación que escale contigo.')],
  [('Brands starting to sell online', 'You want to launch your first store with a well-designed foundation that is easy to manage.'), ('Stores that do not convert', 'You get visits but few purchases. We review structure and design to make buying easier.'), ('Growing catalogs', 'You need collections, pages and navigation that scale with you.')],
  ['Tienda configurada y publicada', 'Diseño para celular y computador', 'Páginas clave: inicio, colección, producto y contacto', 'Carga inicial de productos (según lo acordado)', 'Guía básica para administrar la tienda'],
  ['Store set up and published', 'Design for mobile and desktop', 'Key pages: home, collection, product and contact', 'Initial product upload (as agreed)', 'Basic guide to manage the store']),
 'social': _e('Cuando tu contenido se ve coherente, tu marca se vuelve reconocible.', 'When your content looks consistent, your brand becomes recognizable.',
  [('Marcas con contenido irregular', 'Publicas, pero cada pieza se ve distinta. Necesitas un sistema que lo unifique.'), ('Equipos con poco tiempo', 'Quieres plantillas editables para producir más rápido sin perder calidad.'), ('Campañas y lanzamientos', 'Necesitas piezas y anuncios alineados con la marca.')],
  [('Brands with irregular content', 'You post, but every piece looks different. You need a system to unify it.'), ('Teams short on time', 'You want editable templates to produce faster without losing quality.'), ('Campaigns and launches', 'You need pieces and ads aligned with the brand.')],
  ['Piezas finales en los formatos de cada plataforma', 'Plantillas editables', 'Portadas e historias', 'Archivos listos para publicar', 'Guía breve de uso de las plantillas'],
  ['Final pieces in each platform format', 'Editable templates', 'Covers and stories', 'Files ready to publish', 'Short guide for using the templates']),
 'editorial': _e('Un buen diseño hace que la información compleja se entienda.', 'Good design makes complex information understandable.',
  [('Organizaciones con informes', 'Necesitas un informe anual o white paper claro y profesional.'), ('Equipos que presentan datos', 'Tienes cifras o procesos y quieres convertirlos en infografías o presentaciones.'), ('Marketing y comunicación', 'Necesitas brochures, flyers o piezas de email alineadas con tu marca.')],
  [('Organizations with reports', 'You need a clear, professional annual report or white paper.'), ('Teams presenting data', 'You have figures or processes and want to turn them into infographics or presentations.'), ('Marketing and communications', 'You need brochures, flyers or email pieces aligned with your brand.')],
  ['Archivos listos para impresión y pantalla', 'Maquetación con jerarquía clara', 'Infografías y gráficos', 'Plantillas editables si las necesitas', 'Versiones para compartir en digital'],
  ['Files ready for print and screen', 'Layout with clear hierarchy', 'Infographics and charts', 'Editable templates if you need them', 'Versions to share digitally']),
}

ESTILO = ('Editorial, minimal, soft studio lighting, clean composition, lots of breathing room, pastel lavender (#afb5e7), '
          'peach (#e9b8b1) and soft pink (#ffbfef) accents with deep ink navy (#14141e), subtle paper and fabric textures, '
          'photorealistic, no text, no logos, no real brands, no watermarks, no people’s faces.')
PROMPTS = {
 'branding': ('Top-down flat lay of a brand identity mockup on a soft lavender surface: a business card, letterhead, a tote bag and a small notebook with an abstract geometric monogram, shadows soft and natural.',
              'Wide panoramic scene of a designer’s desk with printed brand guidelines pages fanned out, color swatches, a pencil and a small plant, calm and elegant.'),
 'tiendas': ('Close-up of a minimalist product packaging box and a small glossy product on a pastel pedestal, next to a laptop showing an abstract blurred online store layout, studio lighting.',
             'Wide panoramic shot of neatly arranged products on shelves and a shipping box with tissue paper, pastel palette, airy and clean.'),
 'social': ('A smartphone standing upright showing an abstract grid of colorful social media posts (no readable text), surrounded by floating soft pastel shapes, studio lighting.',
            'Wide panoramic arrangement of several phones and tablets in a row displaying a consistent abstract visual system in pastel colors, no readable text.'),
 'web': ('A laptop and a tablet on a pastel desk showing an abstract modern website layout with big shapes and blocks (no readable text), soft shadows, top three-quarter view.',
         'Wide panoramic view of a desktop monitor, a phone and a tablet showing responsive abstract web layouts, pastel gradient background.'),
 'editorial': ('A stack of printed brochures, a folded flyer and an open annual report with clean grid layouts and abstract shapes (no readable text), on a soft peach surface, soft light.',
               'Wide panoramic spread of an open magazine-style report with large abstract graphics and a paper clip, calm editorial mood.'),
 'youtube': ('A monitor showing a grid of bold abstract video thumbnails with simple shapes and bright pastel colors (no readable text), a microphone and a camera beside it, studio lighting.',
             'Wide panoramic creator desk with a camera, ring light, headphones and a monitor with abstract thumbnails, pastel palette.'),
}
