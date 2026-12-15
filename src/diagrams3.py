# Tercera tanda: Canvas como en el deck, mapa de navegación y anexo de testeo.
D = {}

def cell(cls, icon, title, body, chip=None):
    c = f'<div class="bc {cls}"><h5><span class="ms">{icon}</span>{title}</h5>{body}'
    if chip: c += f'<span class="bchip {chip[1]}">{chip[0]}</span>'
    return c + '</div>'

D['BMC'] = '<figure class="bmc2 dark-fig"><div class="bg">' + \
 cell('k1', 'handshake', 'Socios clave', '<p>Pañiwe, operador piloto objetivo (sin contacto aún). Municipalidad de La Florida, puente local. Comercios y servicios técnicos para el canje.</p>', ('Supuesto', 'w')) + \
 cell('k2', 'construction', 'Actividades clave', '<p>Configurar el software para el operador piloto y desarrollar la web ciudadana. Mantener vigentes los datos de puntos.</p>') + \
 cell('k3', 'inventory_2', 'Recursos clave', '<p>MVP publicado, sistema de diseño y alianza técnica de backend y logística.</p>') + \
 cell('k4 hi', 'diamond', 'Propuesta de valor', '<div class="who"><span class="ib"><span class="ms">business</span></span><b>Operador</b></div><p>Trazabilidad por aparato y categoría, herramientas para organizar su logística de retiro (agrupar por sector, rutas) y reportes para la Ley REP. Sin flota de e-cycle.</p><div class="who"><span class="ib"><span class="ms">person</span></span><b>Ciudadano</b></div><p>Saber dónde y qué entregar, pedir retiro y recibir un beneficio.</p>') + \
 cell('k5', 'support_agent', 'Relación', '<p>Piloto acompañado con el operador y soporte continuo.</p>') + \
 cell('k6', 'hub', 'Canales', '<p>Web app (PWA) para el ciudadano, sin tienda de apps. Venta directa al operador piloto. Municipio como puente.</p>') + \
 cell('k7', 'groups', 'Segmentos', '<div class="who"><span class="ib"><span class="ms">payments</span></span><b>Podría pagar</b></div><p>Sistema de gestión o productor (por el dato trazado), con el operador piloto como usuario del software. Hipótesis.</p><div class="who"><span class="ib"><span class="ms">person</span></span><b>Usa</b></div><p>Ciudadanos del sur de Santiago; piloto en La Florida.</p>', ('Supuesto', 'w')) + \
 cell('k8', 'receipt_long', 'Estructura de costos', '<p>Desarrollo y hosting del software; incorporación de comercios para el canje. La logística y la flota del retiro son del operador. Montos por estimar.</p>', ('Por estimar', 'g')) + \
 cell('k9 hi', 'trending_up', 'Fuentes de ingreso', '<p>Hipótesis híbrida, no validada con operadores: el operador piloto usa el software (configuración y licencia) y el sistema de gestión o el productor pagaría por el dato trazado, con un cobro variable por aparato o tonelada trazada. e-cycle no es Sistema de Gestión (Ley 20.920, art. 20) ni opera flota propia.</p>', ('Hipótesis · validar con un operador', 'w')) + \
 '</div><figcaption class="cap">Fig. 5.9 · Modelo de negocio, primer borrador (I+E III, evaluación 3). Quién paga es una hipótesis híbrida (el operador usa el software; el sistema de gestión o el productor pagaría por el dato trazado); el ciudadano usa gratis.</figcaption></figure>'

# ---------- Mapa de navegación ----------
tabs = [
 ("explore", "Explorar", "Encontrar dónde entregar", ["Mapa y lista de puntos", "Buscador", "Filtros por aparato · Con beneficios", "Ficha del punto", "Ficha del comercio"]),
 ("local_shipping", "Retiro", "Pedir que lo retiren en casa", ["1 · ¿Qué quieres reciclar?", "2 · ¿Dónde lo retiramos?", "3 · ¿Cuándo te acomoda?", "4 · Revisa tu retiro", "Solicitud recibida y seguimiento"]),
 ("qr_code_scanner", "Escanear", "Entregar en un punto", ["Cámara y lectura del QR", "¿Qué vas a depositar?", "Validando la entrega", "Puntos sumados + dato educativo"]),
 ("redeem", "Beneficios", "Canjear lo acumulado", ["Saldo de puntos", "Canjear", "Historial", "Ver dónde canjear en el mapa"]),
]
cols = ''
for ic, name, job, screens in tabs:
    cols += f'<div class="nm-col"><div class="nm-tab"><span class="ms">{ic}</span><b>{name}</b><small>{job}</small></div><ol>' + ''.join(f'<li>{s}</li>' for s in screens) + '</ol></div>'
D['NAVMAP'] = f'''<figure class="navmap">
<div class="nm-root"><span class="ms">smartphone</span><div><b>e-cycle · web app (PWA)</b><small>Barra de navegación inferior con cuatro destinos</small></div></div>
<div class="nm-bus"></div>
<div class="nm-cols">{cols}</div>
<div class="nm-acc"><span class="ms">person</span><div><b>Cuenta · transversal</b><small>Se crea al final, cuando hace falta: teléfono y código SMS. Sin cuenta, los puntos se guardan 30 días en el navegador.</small></div></div>
<figcaption class="cap">Fig. 5.6 · Mapa de navegación de la capa ciudadana, según el MVP publicado (repositorio e-cycle).</figcaption></figure>'''

# ---------- Anexo de testeo y validación ----------
items = [
 ("groups", "Ciclo 1 · Focus group", "12/11/2026 · ~15 estudiantes de INACAP · MVP en Vercel",
  "Tareas guiadas: encontrar y filtrar un punto, declarar un aparato, canjear y pedir retiro. Audio grabado y transcrito.",
  ["No se sabía cuándo el retiro estaba listo para salir", "No se encontraba dónde canjear", "No se percibía qué recibe cada punto", "«¿Qué es una web app?»: se explicó la PWA"], None),
 ("rate_review", "Revisión experta · Diego Guajardo", "Nov. 2026 · Senior Product Designer, LATAM Airlines",
  "Revisión del prototipo de alta fidelidad entre el ciclo 1 y el 2.",
  ["Peso estimado siempre visible", "Beneficios visibles desde el inicio", "Dirección guardada para no reescribirla", "Sopesar el impacto frente a la baja frecuencia de uso"], None),
 ("analytics", "Ciclo 2 · Test no moderado en Maze", "23–24/11/2026 · 12 personas · Figma V2.1",
  "Siete bloques: dos tareas de prototipo (pedir retiro, encontrar dónde canjear), dos escalas, un ranking, una pregunta abierta y frecuencia de descarte.",
  ["Retiro: 91,7 % de éxito, 40,1 % de clics fallidos", "Canje: 75 % de éxito, 25 % de abandono", "10 de 12 descartan cada 2–3 años o casi nunca", "6 de 10 piden saber qué pasó con su aparato"], ("Ver reporte de Maze", "https://app.maze.co/report/e-cycle-Retiro-y-beneficios/xX_q6E2r_UXWw9OS7qy0dwz89ydK1-zR/intro")),
 ("engineering", "Sesión con Daniel Muñoz · consultor técnico", "Nov. 2026 · presencial",
  "Navegó el MVP en persona. No se registró feedback escrito de esa sesión; su mirada técnica está en la entrevista del 15/09 (Taller, evaluación 1), que fue simulada a partir del feedback que ya había dado.",
  [], None),
 ("account_balance", "Reunión con la Municipalidad de La Florida", "17/11/2026 · Valeria Gutiérrez, Aseo y Ornato",
  "Cómo opera la recolección en la comuna y contacto directo de Pañiwe.",
  ["En los puntos fijos llegan otros desechos por falta de información", "Trabajan solo con Pañiwe; lo eligieron por confiabilidad logística", "Lo que Pañiwe no recibe (refrigeradores) queda sin derivación"], None),
]
from registros import REG
REGKEY = {"Ciclo 1 · Focus group": "focus", "Revisión experta · Diego Guajardo": "guajardo", "Ciclo 2 · Test no moderado en Maze": "maze",
          "Sesión con Daniel Muñoz · consultor técnico": "daniel", "Reunión con la Municipalidad de La Florida": "muni"}
cards = ''
for ic, t, meta, desc, finds, link in items:
    f = ''.join(f'<li>{x}</li>' for x in finds)
    l = f'<a class="btn ghost sm" href="{link[1]}" target="_blank" rel="noopener">{link[0]} ↗</a>' if link else ''
    st = f'<p class="ax-reg">{REG[REGKEY[t]][1]}</p>' if t in REGKEY else ''
    cards += f'<article class="ax-card"><header><span class="ms">{ic}</span><div><b>{t}</b><small>{meta}</small></div></header><p>{desc}</p>' + (f'<ul>{f}</ul>' if f else '') + st + l + '</article>'
D['ANNEXTEST'] = f'<div class="ax-grid">{cards}</div>'

# ---------- Escalera 9R ----------
R=[("R0","Rechazar",0),("R1","Repensar",0),("R2","Reducir",0),("R3","Reutilizar",1),("R4","Reparar",1),("R5","Restaurar",1),("R6","Remanufacturar",1),("R7","Reasignar",1),("R8","Reciclar",2),("R9","Recuperar energía",2)]
mark={"R3":"Chilenter, aguas abajo","R4":"Beneficios del canje","R8":"Recolección e-cycle"}
grp=["Uso y fabricación más inteligentes","Alargar la vida del producto y sus partes","Aprovechar los materiales"]
li=''
for i,(code,name,gi) in enumerate(R):
    if i==0 or R[i-1][2]!=gi:
        li+=f'<li class="n9-g g{gi}"><span>{grp[gi]}</span></li>'
    m=mark.get(code); k=1-i*0.068
    li+=(f'<li class="n9-r g{gi}{" on" if m else ""}" style="--k:{k:.3f}"><b>{code}</b><div class="n9-c"><span class="n9-bar">{name}</span>'
         +(f'<em>{m}</em>' if m else '')+'</div></li>')
D['NINER']=('<figure class="niner"><div class="n9"><div class="n9-ax" aria-hidden="true"><span>Más circular</span><i></i><span>Menos circular</span></div>'
 '<ol aria-label="Escalera 9R, de la estrategia más circular a la menos circular">'+li+'</ol></div>'
 '<figcaption class="cap">Fig. 3.1 · Escalera de estrategias de circularidad (9R), adaptada de <a href="#ref-potting">Potting et al. (2017)</a>. Cada peldaño conserva menos valor que el anterior. En menta, dónde actúa e-cycle.</figcaption></figure>')


# ---------- 5.3.1 Recorrido de un aparato (SVG del borrador, con clases propias) ----------
import os as _os, re as _re
_svg = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'diagrama-flujo-solucion.svg')).read()
_svg = _re.sub(r'<style>.*?</style>', '', _svg, flags=_re.S)
_svg = _re.sub(r'<metadata>.*?</metadata>', '', _svg, flags=_re.S)
_svg = _re.sub(r'\sxmlns:c2pa="[^"]*"', '', _svg)
_svg = _re.sub(r'class="([^"]+)"', lambda m: 'class="' + ' '.join('fs-' + c for c in m.group(1).split()) + '"', _svg)
for _v in ('prs','exs','pjs','outs','line'): _svg = _svg.replace(f'var(--{_v})', f'var(--fs-{_v})')
_svg = _svg.replace('aria-labelledby="t d"','aria-labelledby="fs-t fs-d"').replace('<title id="t">','<title id="fs-t">').replace('<desc id="d">','<desc id="fs-d">')
_svg = _svg.replace('<svg ', '<svg class="fs-svg" ', 1)
D['FLOW'] = ('<figure class="flowsol flowrec"><div class="scrollx">' + _svg + '</div>' +
  '<figcaption class="cap">Fig. 5.3 · Recorrido de un aparato en e-cycle, en los mismos siete pasos que registra el backend de prueba. Verde: existe hoy y queda registrado. '
  'Ámbar punteado: propuesto, sin operador que lo ejecute; solo se simula en la consola de trazabilidad. Violeta punteado: proyección o hipótesis sin validar. Gris: actor externo a e-cycle.</figcaption></figure>')


# ---------- 5.9 Quién paga y qué recibe (mismo lenguaje que Fig. 5.3) ----------
def _box(x, y, w, h, cls, title, lines, tc='fs-t', sc='fs-s'):
    cx = x + w / 2
    o = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/>'
    o += f'<text class="{tc}" x="{cx}" y="{y + 32}" text-anchor="middle">{title}</text>'
    for i, l in enumerate(lines):
        o += f'<text class="{sc}" x="{cx}" y="{y + 54 + i * 17}" text-anchor="middle">{l}</text>'
    return o
def _lab(x, y, lines, anchor='start', cls='pf-m', w=None):
    """Rótulo de flecha sobre una placa blanca, para que la línea no lo pise."""
    n = max(len(l) for l in lines); w = w or n * 6.6 + 14; h = len(lines) * 16 + 8
    rx = x - 7 if anchor == 'start' else (x - w + 7 if anchor == 'end' else x - w / 2)
    o = f'<rect class="pf-plate" x="{rx:.0f}" y="{y - 15}" width="{w:.0f}" height="{h}" rx="5"/>'
    for i, l in enumerate(lines):
        c = cls + (' pf-b' if i == 0 and cls.endswith('b0') else '')
        o += f'<text class="{cls}" x="{x}" y="{y + i * 16}" text-anchor="{anchor}">{l}</text>'
    return o
Y = 24
pf = ('<svg class="fs-svg pf-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 660" role="img" aria-labelledby="pf-t pf-d">'
      '<title id="pf-t">Quién paga y qué recibe en e-cycle (hipótesis no validada)</title>'
      '<desc id="pf-d">El productor financia al sistema de gestión, que paga a los operadores. Hipótesis H1: el sistema de gestión, o el productor si no hay sistema, paga a e-cycle una suscripción por trazabilidad verificable. Hipótesis H2: el operador paga una tarifa baja, no nula. e-cycle entrega al ciudadano la declaración, el escaneo y dónde dejar el aparato, y al conductor rutas agrupadas. El pagador ancla compra un registro por aparato para reportar sus metas.</desc>'
      '<defs><marker id="pf-am" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--fs-exs)"/></marker>'
      '<marker id="pf-ad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--fs-line)"/></marker></defs>'
      '<rect class="fs-bg" width="1000" height="660"/>'
      f'<text class="fs-lane" x="30" y="{Y + 6}">QUIÉN PAGA Y QUÉ RECIBE · HIPÓTESIS, NO VALIDADA CON NINGÚN PAGADOR</text>')
T = Y + 28  # fila superior
pf += _box(30, T, 220, 96, 'fs-out', 'Productor / importador', ['obligado por Ley REP (art. 20)', 'metas exigibles desde 7-may-2028'])
pf += _box(390, T, 220, 96, 'fs-out', 'Sistema de gestión', ['p. ej. TRAEE: colectivo de', 'productores, sin fines de lucro'])
pf += _box(750, T, 220, 96, 'fs-out', 'Operador piloto', ['recolecta y valoriza', 'p. ej. Pañiwe (sin contacto)'])
my = T + 48
pf += f'<path class="pf-money" d="M250 {my} H388" marker-end="url(#pf-am)"/><path class="pf-money" d="M610 {my} H748" marker-end="url(#pf-am)"/>'
pf += _lab(320, my - 14, ['financia el sistema'], 'middle', 'pf-m') + _lab(680, my - 14, ['paga a operadores'], 'middle', 'pf-m')
E = T + 216  # e-cycle
pf += f'<rect class="pf-core" x="380" y="{E}" width="240" height="112" rx="14"/>'
pf += f'<text class="pf-core-t" x="500" y="{E + 38}" text-anchor="middle">e-cycle</text>'
pf += f'<text class="pf-core-s" x="500" y="{E + 62}" text-anchor="middle">software de gestión y trazabilidad</text>'
pf += f'<text class="pf-core-n" x="500" y="{E + 84}" text-anchor="middle">no es SG · sin flota · no recolecta</text>'
# H1: sistema de gestión -> e-cycle
pf += f'<path class="pf-money pf-h1" d="M500 {T + 96} V{E - 2}" marker-end="url(#pf-am)"/>'
pf += _lab(516, T + 146, ['H1 · ancla: suscripción', 'por trazabilidad verificable'], 'start', 'pf-m', 196)
# productor directo
pf += f'<path class="pf-money" d="M140 {T + 96} V{E + 34} H378" marker-end="url(#pf-am)"/>'
pf += _lab(156, T + 152, ['o paga directo', '(si no hay SG)'], 'start', 'pf-m', 112)
# H2: operador (punteada)
pf += f'<path class="pf-money pf-low" d="M860 {T + 96} V{E + 34} H622" marker-end="url(#pf-am)"/>'
pf += _lab(844, T + 152, ['H2 · tarifa', 'baja, no nula'], 'end', 'pf-m', 104)
# valor hacia los usuarios
B = E + 196  # fila inferior
pf += f'<path class="pf-data" d="M378 {E + 80} H140 V{B - 2}" marker-end="url(#pf-ad)"/>'
pf += _lab(156, E + 126, ['declarar, escanear', 'y dónde dejarlo'], 'start', 'pf-d', 128)
pf += f'<path class="pf-data" d="M622 {E + 80} H860 V{B - 2}" marker-end="url(#pf-ad)"/>'
pf += _lab(844, E + 126, ['rutas agrupadas'], 'end', 'pf-d', 112)
pf += _box(30, B, 220, 78, 'fs-ex', 'Ciudadano', ['entrega gratis (DS 22)'])
pf += _box(750, B, 220, 78, 'fs-pj', 'Conductor', ['app de ruta (diseño, proyección)'])
# lo que compra el pagador
pf += f'<path class="pf-data pf-dot" d="M500 {E + 112} V{B - 2}"/>'
pf += f'<rect class="pf-note" x="345" y="{B}" width="310" height="96" rx="12"/>'
pf += f'<text class="fs-n" x="365" y="{B + 26}">LO QUE COMPRA EL PAGADOR ANCLA</text>'
for i, l in enumerate(['Un registro por aparato: de dónde salió,', 'quién lo retiró, adónde llegó y qué se', 'valorizó, para reportar sus metas.']):
    pf += f'<text class="fs-s" x="365" y="{B + 48 + i * 17}">{l}</text>'
L = B + 124  # leyenda
lg = [('line', 'pf-money', 'Dinero (hipótesis de pago)'), ('line', 'pf-money pf-low', 'Pago bajo, no nulo'), ('line', 'pf-data', 'Dato o servicio'),
      ('box', 'fs-out', 'Actor externo'), ('box', 'fs-ex', 'Capa ciudadana (existe hoy)'), ('box', 'fs-pj', 'Proyección')]
for j, (kind, c, t) in enumerate(lg):
    x, ly = 30 + (j % 3) * 250, L + (j // 3) * 26
    if kind == 'line': pf += f'<path class="{c}" d="M{x} {ly} H{x + 26}"/>'
    else: pf += f'<rect class="{c}" x="{x + 2}" y="{ly - 8}" width="22" height="16" rx="4"/>'
    pf += f'<text class="fs-s" x="{x + 36}" y="{ly + 4}">{t}</text>'
pf += '</svg>'
D['PAYFLOW'] = ('<figure class="flowsol payflow"><div class="scrollx">' + pf + '</div>'
  '<figcaption class="cap">Fig. 5.11 · Flujo hipotético de valor y dinero. H1 (ancla): el productor o el sistema de gestión paga una suscripción por trazabilidad verificable. H2: el operador usa Gestión y Conductor con una tarifa baja, no nula. Proyección no validada con ningún pagador.</figcaption></figure>')
