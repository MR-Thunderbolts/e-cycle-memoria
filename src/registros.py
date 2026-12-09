# Pies de página: registros de la evidencia de campo.
# En content.md (y en los bloques) se marca con [^clave]; build.py numera las
# notas en orden de aparición y las pone al pie de cada sección (h2).
# Regla: no se inventan enlaces. Si el registro no tiene enlace público se dice;
# si no existe, se rotula «registro no conservado».

MAZE = 'https://app.maze.co/report/e-cycle-Retiro-y-beneficios/xX_q6E2r_UXWw9OS7qy0dwz89ydK1-zR/intro'
FIGMA_PRODUCTO = 'https://www.figma.com/design/JZAtWuWnesyXYAVKl7o0G4'

def _chip(cls, txt):
    return f'<span class="chip {cls}">{txt}</span>'

LINEA = _chip('c-ver', 'Registro en línea')
ARCHIVO = _chip('c-ver', 'Archivo del autor') + ' ' + _chip('c-sup', 'Sin enlace público')
NO_CONS = _chip('c-int', 'Registro no conservado')
CONFIRMAR = _chip('c-sup', 'Por confirmar')

REG = {
    'maze': ('Test no moderado en Maze (ciclo 2), 23 y 24/11/2026, 12 participantes. '
             f'Reporte: <a href="{MAZE}" target="_blank" rel="noopener">app.maze.co · e-cycle Retiro y beneficios ↗</a>', LINEA),
    'focus': ('Focus group sobre el MVP (ciclo 1), 12/11/2026, cerca de 15 estudiantes de INACAP. '
              'Audio transcrito, conservado por el autor.', ARCHIVO),
    'muni': ('Reunión con Valeria Gutiérrez, Dirección de Medio Ambiente, Aseo, Ornato y Operaciones de la '
             'Municipalidad de La Florida, 17/11/2026. Registro conservado por el autor.', ARCHIVO),
    'terreno': ('Visita a terreno en La Florida y conversación con la junta de vecinos, 20/10/2026. '
                'Sin fotografías ni notas conservadas; se informa como relato.', NO_CONS),
    'daniel': ('Sesión presencial de navegación del MVP con Daniel Muñoz, consultor técnico, noviembre de 2026. '
               'No se tomó registro escrito.', NO_CONS),
    'guajardo': ('Revisión experta de Diego Guajardo, noviembre de 2026. Fue verbal: no hay registro escrito.', _chip('c-int', 'Verbal, sin registro escrito')),
    'encuesta': ('Encuesta exploratoria a ciudadanos, 21/09/2025, 12 respuestas. Falta confirmar si se conservan '
                 'los resultados exportados.', CONFIRMAR),
    'panwe': ('Correo exploratorio a Pañiwe, 29/09/2026, sin respuesta. No se conserva copia del correo.', NO_CONS),
}
