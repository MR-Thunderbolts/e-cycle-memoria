# Cuarta tanda (09/12/2026): el sistema completo como proyección.
# Fuente de diseño: FigJam 04 · Pizarra UX, página «Sistema completo · proyección» (2333:44).
# Pantallas: Figma 02 · Producto, páginas «Gestión · proyección» (1:31040) y «Conductor · proyección» (1:30020).
D = {}

FIG = 'https://www.figma.com/design/JZAtWuWnesyXYAVKl7o0G4/02-Producto'
CHIP = {
    'ver': '<em class="chip c-ver">Existe hoy</em>',
    'sup': '<em class="chip c-sup">Propuesto</em>',
    'pro': '<em class="chip c-pro">Proyección</em>',
    'ext': '<em class="chip c-ext">Fuera de e-cycle</em>',
    'prueba': '<em class="chip c-ver">Versión de prueba</em>',
}

# ---------- Pantallas de Gestión y Conductor ----------
def shot(src, alt, w, h, title, desc, cls=''):
    return (f'<figure class="shot {cls}"><div class="shot-f"><img src="img/sistema/{src}" alt="{alt}" width="{w}" height="{h}" decoding="async"></div>'
            f'<figcaption><b>{title}</b><span>{desc}</span></figcaption></figure>')

D['SCREENS'] = f'''<div class="screens">
<section class="sc-g" aria-labelledby="sc-g-t">
 <header><span class="eyebrow">Capa 2 · Gestión</span><h4 id="sc-g-t">Panel del operador: escritorio y tablet</h4>{CHIP['pro']}
 <p class="btns"><a class="btn ghost" href="{FIG}?node-id=1-31040" target="_blank" rel="noopener">Ver las 6 pantallas en Figma ↗</a></p></header>
 <div class="sc-row g">
  {shot('gestion-resumen.png', 'Panel de Gestión: kilos recolectados en el mes, avance de la meta anual, retiros, lotes sin certificado, metas por categoría y tabla de lotes', 1440, 900, 'Resumen', 'Kilos del mes, avance de la meta por categoría y lotes con su estado.', 'wide')}
  {shot('gestion-trazabilidad.png', 'Lote seleccionado con su línea de tiempo: retirado en domicilio, recibido en centro de acopio, en tratamiento, valorizado y certificado', 1440, 900, 'Lotes y trazabilidad', 'Cada lote muestra su recorrido; los pasos sin registro quedan pendientes.', 'wide')}
  {shot('gestion-recepcion.png', 'Formulario en tablet para registrar la recepción: foto del lote, origen, categoría, peso en báscula y aviso de diferencia con lo declarado en ruta', 1024, 768, 'Registrar recepción · tablet', 'Peso en báscula, segunda clasificación y diferencia con lo declarado en ruta.', 'wide')}
 </div>
</section>
<section class="sc-c" aria-labelledby="sc-c-t">
 <header><span class="eyebrow">Capa 3 · Conductor</span><h4 id="sc-c-t">App del conductor: una mano, a pleno sol</h4>{CHIP['pro']}
 <p class="btns"><a class="btn ghost" href="{FIG}?node-id=1-30020" target="_blank" rel="noopener">Ver las 7 pantallas en Figma ↗</a></p></header>
 <div class="sc-row c">
  {shot('conductor-ruta.png', 'Ruta del día con cinco paradas y su estado: retirado, no retirado, en curso y pendiente', 390, 844, 'Ruta del día', 'Paradas del sector con su estado. «2 por enviar»: guarda sin señal y envía después.', 'mobile')}
  {shot('conductor-parada.png', 'Parada en curso: dirección, horario, aparatos, nota del vecino, peso aproximado, agregar foto y botón mantén para confirmar', 390, 1000, 'Parada', 'Aparatos, nota del vecino, peso, foto y «mantén para confirmar» para evitar toques accidentales.', 'mobile')}
  {shot('conductor-no-pude.png', 'Hoja inferior con los motivos para no retirar: nadie en casa, no encuentro la dirección, el aparato no corresponde, no hay acceso, otro motivo', 390, 1000, 'No pude retirar', 'Cinco motivos tipificados: el operador sabe por qué falló una parada.', 'mobile')}
 </div>
</section>
<p class="cap">Fig. 5.3b · Pantallas de las capas del operador en Figma (02 · Producto). Son diseño, sin código ni prueba con un operador: «Reciclajes del Sur SpA», «Valorizadora Andes», los lotes, las direcciones y todas las cifras son datos de ejemplo.</p>
</div>'''

# ---------- Arquitectura propuesta ----------
def client(cls, eb, title, sub, items, chip):
    li = ''.join(f'<li>{i}</li>' for i in items)
    return f'<div class="ar-cl {cls}"><span class="eyebrow">{eb}</span><b>{title}</b><small>{sub}</small><ul>{li}</ul>{CHIP[chip]}</div>'

mods = [
    ('person', 'Cuentas', 'Teléfono y código SMS; cuenta opcional.', ''),
    ('location_on', 'Puntos y mapa', 'Puntos, horarios y qué acepta cada uno.', ''),
    ('edit_note', 'Declaraciones', 'Categoría y cantidad que declara la persona.', 'En prueba'),
    ('local_shipping', 'Retiros y sectores', 'Junta solicitudes por sector hasta la carga mínima.', 'En prueba'),
    ('route', 'Rutas', 'Ruta del día y lista de paradas por conductor.', ''),
    ('inventory_2', 'Recepción y lotes', 'Peso real, segunda clasificación y lotes.', 'Simulado'),
    ('timeline', 'Trazabilidad', 'Registro de eventos: solo se agrega, no se edita.', 'En prueba'),
    ('summarize', 'Reportes y beneficios', 'Kilos por categoría para la meta; saldo y canje.', ''),
]
mods_html = ''.join(f'<li class="{"on" if st == "En prueba" else ("sim" if st else "")}"><span class="ms">{i}</span><b>{t}</b><small>{d}</small>' + (f'<i class="ar-st">{st}</i>' if st else '') + '</li>' for i, t, d, st in mods)
ext = [('Operador piloto', 'Camión, personal y acopio. Pañiwe como objetivo, sin contacto.'),
       ('Valorizador', 'Midas, Chilenter. e-cycle solo registra la entrega.'),
       ('Sistema de gestión', 'TRAEE. Recibiría el reporte. Sin contacto.'),
       ('Comercios del canje', 'Hoy, de ejemplo.'),
       ('Servicios de terceros', 'SMS para el código, mapas.')]
ext_html = ''.join(f'<li><b>{t}</b><small>{d}</small></li>' for t, d in ext)

D['SYSARQ'] = f'''<figure class="sysarq">
<div class="ar-lab">Clientes · lo que ve cada usuario</div>
<div class="ar-cls">
 {client('on', 'Capa 1 · Ciudadano', 'Web app (PWA)', 'React 19 · TypeScript · Vite · Vercel', ['Explorar puntos', 'Retiro a domicilio (propuesta)', 'Escanear y declarar', 'Beneficios y canje'], 'ver')}
 {client('', 'Capa 2 · Gestión', 'Panel del operador', 'Web en escritorio y tablet', ['Resumen y metas', 'Registrar recepción', 'Lotes y trazabilidad', 'Certificados y exportar'], 'pro')}
 {client('', 'Capa 3 · Conductor', 'App del conductor', 'Celular, alto contraste, sin señal', ['Ruta del día', 'Parada y confirmación', 'Peso y foto', 'Motivos de no retiro'], 'pro')}
</div>
<div class="ar-link"><span class="ms">swap_vert</span>Una sola API para los tres clientes · hoy, versión de prueba</div>
<div class="ar-api">
 <div class="ar-api-h"><div><span class="eyebrow">Backend · propuesto, con versión de prueba</span><b>API de e-cycle</b><small>Un servicio, ocho módulos. Cada paso del aparato se guarda como un evento. Los módulos marcados ya corren en el backend de prueba (Supabase).</small></div>{CHIP['sup']}</div>
 <ul class="ar-mods">{mods_html}</ul>
</div>
<div class="ar-link"><span class="ms">swap_vert</span>Lee y escribe</div>
<div class="ar-data">
 <div><b>Base de datos relacional</b><small>Personas, puntos, solicitudes, rutas, recepciones y lotes. Hoy, PostgreSQL en el backend de prueba (sin personas reales ni rutas).</small>{CHIP['prueba']}</div>
 <div><b>Registro de eventos</b><small>Una fila por cada cosa que le pasa a un aparato o lote: quién, cuándo y dónde. Solo se agrega: la base de datos impide editar o borrar.</small>{CHIP['prueba']}</div>
 <div><b>Archivos</b><small>Fotos de retiro y de recepción; certificados en PDF.</small>{CHIP['sup']}</div>
</div>
<div class="ar-lab">Fuera de e-cycle · con quién se conectaría</div>
<ul class="ar-ext">{ext_html}</ul>
<figcaption class="cap">Fig. 5.3c · Arquitectura propuesta del sistema completo. Solo la capa ciudadana existe en código; desde diciembre de 2026 escribe en un backend de prueba que implementa la base de datos, el registro de eventos y los módulos marcados «En prueba» (los de recepción y lotes solo se simulan), mientras Gestión, Conductor y las conexiones con otros actores son una propuesta sin implementar ni validar. Fuente: elaboración propia (FigJam 04 · Pizarra UX, «Sistema completo · proyección»).</figcaption>
</figure>'''

# ---------- Cadena de trazabilidad (reemplaza la tabla de datos) ----------
steps = [
    ('1', 'Declarado', 'Ciudadano', 'Categoría y cantidad', 'ver', 'Registrado en el backend de prueba'),
    ('2', 'Solicitado o entregado', 'Ciudadano', 'Sector, día y franja; o el punto del QR', 'ver', 'Registrado con código; nadie lo recibe'),
    ('3', 'Retirado', 'Conductor', 'Peso aproximado, foto y hora', 'pro', ''),
    ('4', 'Recibido', 'Gestión', 'Peso en báscula, categoría corregida y diferencia', 'pro', ''),
    ('5', 'En lote', 'Gestión', 'Lote con identificador', 'pro', ''),
    ('6', 'Entregado al valorizador', 'Gestión y valorizador', 'Destino, fecha y certificado', 'pro', ''),
    ('7', 'Reportado', 'Gestión → sistema de gestión', 'Kilos por categoría para la meta', 'pro', ''),
]
# Carriles por actor (12/12/2026): el aparato baja por los carriles de quien lo registra.
import html as _h
LANES = ['Ciudadano', 'Conductor', 'Gestión', 'Valorizador', 'Sistema de gestión']
LANE_OF = [0, 0, 1, 2, 2, 3, 4]
_W, _LW, _LH, _TOP, _CS = 1000, 140, 104, 34, 9
_CW = (_W - _LW) / 7
def _cx(i): return _LW + _CW * i + _CW / 2
def _ly(l): return _TOP + _LH * l + 26
def _seg(x0, y0, x1, y1):
    dist = abs(x1 - x0) + abs(y1 - y0); n = max(1, int(dist // (_CS + 3))); pts = []
    for q in range(n + 1):
        d = q / n * dist
        if d <= abs(x1 - x0): pts.append((x0 + (1 if x1 > x0 else -1) * d, y0))
        else: pts.append((x1, y0 + (1 if y1 > y0 else -1) * (d - abs(x1 - x0))))
    return pts
def _wrap(t, w=18):
    out, ln = [], ''
    for word in t.split():
        if ln and len(ln + ' ' + word) > w: out.append(ln); ln = word
        else: ln = (ln + ' ' + word).strip()
    return out + [ln]
sv = [f'<svg viewBox="0 0 {_W} {_TOP + _LH * 5 + 6}" class="trl-svg" role="img" aria-label="Recorrido de un aparato por quien lo registra: siete pasos en cinco carriles">']
for i in range(7): sv.append(f'<text x="{_cx(i):.0f}" y="18" class="trl-col">PASO {i + 1}</text>')
for j, L in enumerate(LANES):
    y = _TOP + _LH * j
    sv.append(f'<rect x="0" y="{y}" width="{_W}" height="{_LH}" class="trl-lane{" alt" if j % 2 else ""}"/><text x="14" y="{y + 30}" class="trl-lab">{L}</text>')
for i, (n, t, who, data, k, note) in enumerate(steps):
    x, y = _cx(i), _ly(LANE_OF[i])
    g = [f'<g class="trs {k}">']
    for r in range(3):
        for c in range(3):
            g.append(f'<rect x="{x - 14 + c * 10:.1f}" y="{y - 14 + r * 10:.1f}" width="8" height="8" rx="2" class="trl-node"/>')
    g.append(f'<text x="{x - 22:.0f}" y="{y - 12}" class="trl-n" text-anchor="end">{n}</text>')
    g.append(f'<text x="{x:.0f}" y="{y + 33}" class="trl-t" text-anchor="middle">{_h.escape(t)}</text>')
    for q, ln in enumerate(_wrap(data)[:4]):
        g.append(f'<text x="{x:.0f}" y="{y + 49 + q * 14}" class="trl-d" text-anchor="middle">{_h.escape(ln)}</text>')
    if i < 6:
        x1, y1 = _cx(i + 1), _ly(LANE_OF[i + 1]); kk = 'ver' if steps[i + 1][4] == 'ver' else 'pro'
        pts = _seg(x + 19, y, x1 - 19, y1) if y == y1 else _seg(x + 19, y, x1, y)+_seg(x1, y, x1, y1 - 19)[1:]
        for px, py in pts:
            g.append(f'<rect x="{px - _CS / 2:.1f}" y="{py - _CS / 2:.1f}" width="{_CS}" height="{_CS}" rx="2" class="trl-c {kk}"/>')
    g.append('</g>'); sv.append(''.join(g))
sv.append('</svg>')
D['TRACE'] = f'''<figure class="trace7 trlanes">
{''.join(sv)}
<div class="trl-leg"><span class="lg ver"></span>Registrado hoy (backend de prueba) <span class="lg pro"></span>Proyección: sin operador, solo simulado en la consola</div>
<figcaption class="cap">Fig. 5.3d · Recorrido de un aparato según quién lo registra. Hoy solo el tramo del ciudadano (pasos 1 y 2) queda registrado en el backend de prueba; del 3 al 7 no hay operador que los registre y solo se simulan en la consola de trazabilidad.</figcaption>
</figure>'''

# ---------- Modelo de datos ----------
ents = [
    ('Persona', 'teléfono, saldo de puntos', 'opcional'),
    ('Punto', 'dirección, comuna, categorías aceptadas', ''),
    ('Declaración', 'persona, punto o solicitud, categoría, cantidad', ''),
    ('Solicitud de retiro', 'dirección, sector, día, franja, peso estimado', ''),
    ('Sector', 'zona, carga acumulada, capacidad del camión', ''),
    ('Ruta', 'fecha, conductor, sector', ''),
    ('Parada', 'ruta, solicitud, estado, motivo si falló', ''),
    ('Recepción', 'peso real, categoría corregida, foto', ''),
    ('Lote', 'categoría, peso total, estado, valorizador', ''),
    ('Evento', 'aparato o lote, tipo, quién, cuándo, dónde', 'solo se agrega'),
    ('Reporte', 'periodo, kilos por categoría, lotes', ''),
    ('Canje', 'persona, comercio, beneficio, código', ''),
]
en_html = ''.join(f'<li><b>{t}</b><small>{f}</small>' + (f'<em>{n}</em>' if n else '') + '</li>' for t, f, n in ents)
D['DMODEL'] = f'''<figure class="dmodel">
<ul>{en_html}</ul>
<p class="dm-rel"><span>Persona → Declaración → Recepción → Lote → Reporte</span><span>Solicitud → Parada → Ruta</span><span>Todo cambio de estado escribe un Evento</span></p>
<figcaption class="cap">Fig. 5.3e · Modelo de datos básico propuesto, en doce entidades. <span class="chip c-sup">Propuesto · no implementado</span></figcaption>
</figure>'''
