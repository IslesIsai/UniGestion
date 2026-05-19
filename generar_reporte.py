"""
Genera el PDF del reporte de análisis del proyecto UniGestion.
Ejecutar: python generar_reporte.py
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from datetime import date
import os

OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Reporte_UniGestion.pdf")

# ── Colores ───────────────────────────────────────────────────────────────────
MORADO       = colors.HexColor("#5E4B7E")
MORADO_CLARO = colors.HexColor("#EDE9F5")
ROJO         = colors.HexColor("#C0392B")
NARANJA      = colors.HexColor("#E67E22")
VERDE        = colors.HexColor("#27AE60")
AZUL         = colors.HexColor("#2980B9")
GRIS_TEXTO   = colors.HexColor("#2C2C2C")
GRIS_FONDO   = colors.HexColor("#F5F5F5")
BLANCO       = colors.white

# ── Estilos ───────────────────────────────────────────────────────────────────
styles = getSampleStyleSheet()
_counter = [0]

def estilo(padre="Normal", **kwargs):
    _counter[0] += 1
    name = f"custom_{_counter[0]}"
    return ParagraphStyle(name, parent=styles[padre], **kwargs)

titulo_doc  = estilo("Title",   fontSize=22, textColor=MORADO,
                     spaceAfter=4, alignment=TA_CENTER, fontName="Helvetica-Bold")
subtitulo   = estilo("Normal",  fontSize=11, textColor=GRIS_TEXTO,
                     spaceAfter=2, alignment=TA_CENTER)
fecha_st    = estilo("Normal",  fontSize=9,  textColor=colors.grey,
                     spaceAfter=16, alignment=TA_CENTER)
h1          = estilo("Normal",  fontSize=13, textColor=BLANCO,
                     spaceAfter=6, spaceBefore=14, fontName="Helvetica-Bold",
                     backColor=MORADO, leftIndent=0, borderPad=6)
h2          = estilo("Normal",  fontSize=11, textColor=MORADO,
                     spaceAfter=4, spaceBefore=10, fontName="Helvetica-Bold")
body        = estilo("Normal",  fontSize=9,  textColor=GRIS_TEXTO,
                     spaceAfter=4, leading=14, alignment=TA_JUSTIFY)
bullet_st   = estilo("Normal",  fontSize=9,  textColor=GRIS_TEXTO,
                     spaceAfter=3, leftIndent=14, leading=13)
code_st     = estilo("Normal",  fontSize=8,  fontName="Courier",
                     textColor=colors.HexColor("#1A1A2E"), backColor=GRIS_FONDO,
                     leftIndent=10, spaceAfter=4, leading=12, borderPad=4)
nota_st     = estilo("Normal",  fontSize=8,  textColor=colors.grey,
                     spaceAfter=6, leftIndent=10, fontName="Helvetica-Oblique")
cell_st     = estilo("Normal",  fontSize=8,  textColor=GRIS_TEXTO, leading=11)
cell_bold   = estilo("Normal",  fontSize=8,  textColor=GRIS_TEXTO,
                     fontName="Helvetica-Bold", leading=11)
cell_white  = estilo("Normal",  fontSize=8,  textColor=BLANCO,
                     fontName="Helvetica-Bold", leading=11)

# ── Helpers ───────────────────────────────────────────────────────────────────
def hr():
    return HRFlowable(width="100%", thickness=1, color=MORADO_CLARO, spaceAfter=6)

def sp(n=6):
    return Spacer(1, n)

def p(text, st=body):
    return Paragraph(text, st)

def b(text):
    return Paragraph(f"• {text}", bullet_st)

def c(text):
    return Paragraph(text, code_st)

def cell(text, bold=False, white=False):
    if white:
        return Paragraph(text, cell_white)
    return Paragraph(text, cell_bold if bold else cell_st)

def tabla(filas, col_widths):
    t = Table(filas, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",     (0, 0), (-1, 0),  MORADO),
        ("TEXTCOLOR",      (0, 0), (-1, 0),  BLANCO),
        ("FONTNAME",       (0, 0), (-1, 0),  "Helvetica-Bold"),
        ("FONTSIZE",       (0, 0), (-1, -1), 8),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [BLANCO, MORADO_CLARO]),
        ("GRID",           (0, 0), (-1, -1), 0.4, colors.HexColor("#CCCCCC")),
        ("VALIGN",         (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING",     (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING",  (0, 0), (-1, -1), 5),
        ("LEFTPADDING",    (0, 0), (-1, -1), 6),
        ("RIGHTPADDING",   (0, 0), (-1, -1), 6),
    ]))
    return t

def badges(items, bg_colors):
    """Fila de etiquetas de colores."""
    data = [[Paragraph(f"<b>{t}</b>",
             estilo("Normal", fontSize=8, textColor=BLANCO, alignment=TA_CENTER))
             for t in items]]
    t = Table(data, colWidths=[4.3*cm]*len(items))
    t.setStyle(TableStyle([
        *[("BACKGROUND", (i,0),(i,0), bg_colors[i]) for i in range(len(items))],
        ("TOPPADDING",    (0,0),(-1,-1), 6),
        ("BOTTOMPADDING", (0,0),(-1,-1), 6),
        ("ALIGN",         (0,0),(-1,-1), "CENTER"),
    ]))
    return t

# ── Story ─────────────────────────────────────────────────────────────────────
story = []

# ── PORTADA ───────────────────────────────────────────────────────────────────
story += [
    sp(30),
    p("UniGestion", titulo_doc),
    p("Reporte de Análisis, Correcciones y Mejoras del Proyecto", subtitulo),
    p(f"Generado el {date.today().strftime('%d de %B de %Y')}", fecha_st),
    hr(),
    sp(8),
    p("Se realizó un análisis exhaustivo del proyecto Django <b>UniGestion</b>, "
      "una aplicación de gestión académica universitaria. El análisis cubrió todos "
      "los módulos: modelos, vistas, servicios, templates, configuración y rutas. "
      "Se identificaron y corrigieron <b>24 problemas</b> distribuidos en cuatro "
      "categorías de severidad, y se crearon <b>9 archivos faltantes</b> para "
      "completar la funcionalidad del sistema.", body),
    sp(10),
    badges(
        ["5 Errores Críticos", "6 Errores Integración", "7 Config/Seguridad", "9 Archivos Creados"],
        [ROJO, NARANJA, AZUL, VERDE]
    ),
    sp(16),
]

# ── SECCIÓN 1: Errores críticos ───────────────────────────────────────────────
story += [
    p("1.  Errores Críticos Corregidos", h1), sp(4),
    p("Estos errores impedían que el proyecto arrancara o causaban excepciones "
      "inmediatas al acceder a cualquier URL.", body),
    sp(6),
]

criticos = [
    [cell("Archivo", bold=True), cell("Error", bold=True), cell("Corrección", bold=True)],
    [cell("urls.py (app)"),
     cell("Importaba 'from . import views' — módulo inexistente → ImportError al arrancar"),
     cell("Reescrito con imports explícitos. Agregadas 4 rutas faltantes.")],
    [cell("crear_evaluacion_view.py"),
     cell("Variables 'materias' y 'tipos' usadas antes de asignarse en el POST → UnboundLocalError"),
     cell("Movidas al inicio de la función, antes del bloque POST.")],
    [cell("añadir_nota_view.py"),
     cell("Typo 'materia__usaurio' en el filtro ORM → FieldError en base de datos"),
     cell("Corregido a 'materia__usuario'.")],
    [cell("crear_evaluacion.html"),
     cell("Tag sin {% if %}: '{% tipo_seleccionado == valor %}' → TemplateSyntaxError"),
     cell("Corregido a '{% if tipo_seleccionado == valor %}selected{% endif %}'.")],
    [cell("tareas_view.py"),
     cell("Sin autenticación ni filtro por usuario → fuga de datos entre usuarios"),
     cell("Agregada verificación de sesión y filtro por usuario.")],
]
story += [tabla(criticos, [4.5*cm, 6*cm, 6.5*cm]), sp(12)]

# ── SECCIÓN 2: Errores de integración ────────────────────────────────────────
story += [
    p("2.  Errores de Integración Corregidos", h1), sp(4),
    p("Errores que no impedían el arranque pero rompían funcionalidades específicas "
      "en tiempo de ejecución.", body),
    sp(6),
]

integracion = [
    [cell("Archivo", bold=True), cell("Problema", bold=True), cell("Corrección", bold=True)],
    [cell("perfil_view.py"),
     cell("Faltaba 'usuario' en el contexto — el template lo usa para nombre y foto"),
     cell("Agregado 'usuario': usuario al diccionario de contexto.")],
    [cell("perfil_services.py"),
     cell("info_academica() devolvía un QuerySet pero el template lo usaba como objeto único"),
     cell("Cambiado a .first() para retornar el objeto o None.")],
    [cell("estadisticas_services.py"),
     cell("Claves del dict no coincidían con el template: 'materias_label' vs 'materias_labels'"),
     cell("Renombradas las claves. Datos serializados a JSON para Chart.js.")],
    [cell("detalles_materia_view.py"),
     cell("No verificaba que la materia perteneciera al usuario — acceso cruzado posible"),
     cell("Agregado filtro usuario=usuario en get_object_or_404.")],
    [cell("detalles_materias_services.py"),
     cell("Solo tenía horario_materia(). Faltaban evaluaciones_materia(), tareas_materia() y promedio_materia()"),
     cell("Implementadas las 3 funciones faltantes con sus queries ORM.")],
    [cell("materias.html"),
     cell("Usaba '{{ materia.promedio }}' — atributo inexistente en el modelo Materia"),
     cell("Eliminado. El promedio se calcula en la vista de detalles.")],
    [cell("tareas.html"),
     cell("Faltaba un </div> de cierre — HTML malformado que rompía el layout"),
     cell("Corregida la estructura HTML completa del template.")],
]
story += [tabla(integracion, [4*cm, 6.5*cm, 6.5*cm]), sp(12)]

# ── SECCIÓN 3: Configuración ──────────────────────────────────────────────────
story += [
    p("3.  Errores de Configuración Corregidos", h1), sp(4),
    p("Problemas en settings.py y urls.py que afectaban el funcionamiento "
      "de estáticos, media y templates.", body),
    sp(6),
]

config = [
    [cell("Setting", bold=True), cell("Problema", bold=True), cell("Corrección", bold=True)],
    [cell("STATICFILES_DIR"),
     cell("Typo: faltaba la 'S' final → Django ignoraba la carpeta de estáticos"),
     cell("Corregido a STATICFILES_DIRS (lista).")],
    [cell("TEMPLATES DIRS"),
     cell("Apuntaba a BASE_DIR/templates que no existe"),
     cell("Corregido a BASE_DIR/unigestionAPP/templates.")],
    [cell("MEDIA_URL / MEDIA_ROOT"),
     cell("No configurados → las fotos de perfil (ImageField) no funcionaban"),
     cell("Agregados MEDIA_URL='/media/' y MEDIA_ROOT=BASE_DIR/media.")],
    [cell("LANGUAGE_CODE / TIME_ZONE"),
     cell("'en-us' / 'UTC' — incorrecto para el contexto del proyecto"),
     cell("Cambiado a 'es-es' y 'America/Santo_Domingo'.")],
    [cell("unigestion/urls.py"),
     cell("No servía archivos media en desarrollo"),
     cell("Agregado static(MEDIA_URL, document_root=MEDIA_ROOT) para DEBUG=True.")],
]
story += [tabla(config, [4*cm, 6.5*cm, 6.5*cm]), sp(12)]
