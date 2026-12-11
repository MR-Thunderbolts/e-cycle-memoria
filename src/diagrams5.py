# Quinta tanda (09/12/2026): la versión pre pivote (2025) y el antes/después de pantallas.
# Fuentes:
#  - Bocetos a mano: fotos del 27/09/2025 pegadas en Figma «E-cycle» (carpeta Archivo, clave Marftm9SwwVvavoZ9hLSfu),
#    página «Wire frames», nodos 17:219 y 17:220.
#  - Wireframes: mismo archivo, secciones «Brief-Wireframes» (5:5) y «Wires 27/09» (17:313). Archivo creado el 10/09/2025.
#  - Prototipo con gamificación: capturas del autor (carpeta Capturas/Old-App), código en el repo E-Cycle
#    entre el 01/12/2025 y el 13/10/2026 (commit 9211daa elimina la gamificación).
#  - Hoy: build local de main del repo E-Cycle (47173c6), el mismo que publica Vercel.
D = {}

def img(src, alt, w, h):
    return f'<img src="img/prepivote/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async">'

D['PREPIVOT'] = f'''<figure class="pp">
<ol class="pp-st">
 <li class="pp-s1">
  <header><span class="pp-n">1</span><div><span class="eyebrow">27/09/2025</span><b>Bocetos a mano</b><small>Cuaderno del autor: card del punto, canje y perfil.</small></div></header>
  <div class="pp-sk">
   <div>{img('boceto-card.jpg', 'Boceto a mano de la ficha de un punto: horario, dirección, materiales aceptados en círculos y dos botones; abajo, la card de vista previa con imagen', 480, 557)}</div>
   <div>{img('boceto-canje.jpg', 'Boceto a mano titulado Wire canje / mis puntos: flecha atrás, barra de progreso, imagen de nivel y tarjetas de premios con botón', 470, 750)}</div>
   <div>{img('boceto-perfil.jpg', 'Boceto a mano titulado Wire perfil usuario: cerrar, avatar, botón y lista de opciones', 470, 460)}</div>
  </div>
 </li>
 <li class="pp-s2">
  <header><span class="pp-n">2</span><div><span class="eyebrow">Septiembre de 2025</span><b>Wireframes en Figma</b><small>Escala de grises. El brief ya ponía el problema en lo «poco gratificante».</small></div></header>
  <div class="pp-wf">
   <div class="pp-f">{img('wf-1.jpg', 'Cuatro wireframes en gris: brief del proyecto, home con mapa y puntos A, B y C, proceso de reciclaje con contadores menos y más, y detalle del punto verde', 1600, 679)}</div>
   <div class="pp-f">{img('wf-2.jpg', 'Tres wireframes en gris del 27 de septiembre: card del punto verde sobre el mapa, puntos y canjes con barra de progreso, y perfil ciudadano', 1200, 768)}</div>
  </div>
 </li>
 <li class="pp-s3">
  <header><span class="pp-n">3</span><div><span class="eyebrow">Dic. 2025 – oct. 2026</span><b>Prototipo con gamificación</b><small>Código en el repositorio e-cycle: niveles, multiplicadores, misiones y perks.</small></div></header>
  <div class="pp-ph">
   <div class="pph">{img('old-explorar.jpg', 'Prototipo previo, Explorar: mapa con banner Obtén 2000 puntos por reciclar con Copec', 390, 844)}</div>
   <div class="pph">{img('old-depositar.jpg', 'Prototipo previo, Depositar ítems: contadores por material con multiplicador 1.5x activo', 390, 844)}</div>
   <div class="pph">{img('old-beneficios.jpg', 'Prototipo previo, Beneficios: nivel Ensamblador, misiones y multiplicadores de puntos', 390, 844)}</div>
  </div>
 </li>
</ol>
<figcaption class="cap">Fig. 5.6b · La versión pre pivote, del boceto al prototipo. Bocetos y wireframes hechos por el autor, sin IA: Figma «E-cycle» (carpeta Archivo), página «Wire frames»; archivo creado el 10/09/2025. Prototipo: capturas del autor del código previo al 13/10/2026, cuando se eliminó la gamificación. «Copec» era un comercio de ejemplo, sin acuerdo.</figcaption>
</figure>'''

pairs = [
    ('Explorar', 'old-explorar.jpg', 'new-explorar.jpg',
     'Antes, un banner de puntos de un comercio tapaba el mapa. Hoy, filtros por tipo de aparato y puntos reales.',
     'Explorar antes: mapa con banner de puntos', 'Explorar hoy: mapa con filtros por aparato y punto con beneficios', ''),
    ('Declarar', 'old-depositar.jpg', 'new-declarar.jpg',
     'El conteo por aparato se mantiene; se fue el multiplicador 1.5× y el punto dice qué recibe.',
     'Depositar antes: contadores y multiplicador activo', 'Declarar hoy: contadores por aparato en el punto elegido y total de puntos', ''),
    ('Cierre', 'old-exito.jpg', 'new-gracias.jpg',
     'De «¡Felicitaciones!» a puntos más un dato educativo y la opción de crear cuenta.',
     'Cierre antes: felicitaciones y puntos ganados', 'Cierre hoy: puntos, dato educativo y botón crear cuenta', ''),
    ('Beneficios', 'old-beneficios.jpg', 'new-beneficios.jpg',
     'Niveles, misiones y perks salen; quedan saldo, canje e historial.',
     'Beneficios antes: nivel, misiones y multiplicadores', 'Beneficios hoy: saldo, canje con progreso e historial', ''),
    ('Retiro', 'old-retiro.jpg', 'new-retiro.jpg',
     'De «Próximamente» a un flujo de 4 pasos con peso estimado. Es una propuesta: no hay operador que lo ejecute.',
     'Retiro antes: botón próximamente deshabilitado', 'Retiro hoy: paso 1 de 4, qué quieres reciclar y peso estimado', '<em class="chip c-sup">Propuesta</em>'),
]
cards = ''
for t, a, b, d, alta, altb, chip in pairs:
    cards += (f'<li><header><b>{t}</b>{chip}</header><div class="ad-pair">'
              f'<figure><div class="pph">{img(a, alta, 390, 844)}</div><figcaption>Antes</figcaption></figure>'
              f'<span class="ad-ar" aria-hidden="true">→</span>'
              f'<figure><div class="pph on">{img(b, altb, 390, 844)}</div><figcaption>Hoy</figcaption></figure>'
              f'</div><p>{d}</p></li>')

D['ANTESDESPUES'] = f'''<figure class="ad">
<ul>{cards}</ul>
<figcaption class="cap">Fig. 5.6c · Pares antes/después de la capa ciudadana. Antes: prototipo con gamificación (capturas del autor). Hoy: versión publicada en Vercel (rama main del repositorio e-cycle, 26/11/2026), en modo oscuro. Puntos, comercios y saldos son de ejemplo.</figcaption>
</figure>'''
