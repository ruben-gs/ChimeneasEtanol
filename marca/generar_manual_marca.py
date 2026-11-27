"""Genera el Manual de marca de Aura Chimeneas en PDF.

Uso (desde la raíz del repositorio, con reportlab instalado):
    python3 marca/generar_manual_marca.py

Salida: marca/manual_de_marca_aura_chimeneas.pdf

Cuando se decida un pendiente, actualiza la lista PENDIENTES (y los tokens
de sitio-muestra-metepec/styles.css si cambia un color) y vuelve a generar.
"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Table, TableStyle

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "marca" / "fuentes"
ASSETS = RAIZ / "sitio-muestra-metepec" / "assets"
SALIDA = RAIZ / "marca" / "manual_de_marca_aura_chimeneas.pdf"

VERSION = "Versión 0.1 · noviembre de 2026"

# ---------------------------------------------------------------- Paleta
PALETA = [
    # token, nombre, hex, grupo, uso
    ("--arena", "Arena", "#f4f0e8", "Base", "Fondo principal de todas las piezas."),
    ("--hueso", "Hueso", "#fbf9f4", "Base", "Tarjetas, fichas y superficies claras."),
    ("--piedra", "Piedra", "#e6dfd1", "Base", "Fondo alterno para separar secciones."),
    ("--carbon", "Carbón", "#23241e", "Base", "Texto principal, botones y logotipo."),
    ("--olivo", "Olivo", "#474a3b", "Base", "Bloques oscuros y barra de aviso."),
    ("--barro", "Barro", "#9a5137", "Acento", "Acento sobre fondos claros: enlaces y palabras en cursiva."),
    ("--brasa", "Brasa", "#d9a17a", "Acento", "Acento sobre olivo. Solo texto grande o detalles."),
    ("--llama", "Llama", "#e9873f", "Acento", "Únicamente en la llama de las ilustraciones."),
    ("--piedra-oscura", "Piedra oscura", "#b9b0a0", "Apoyo", "Piedras en ilustraciones y bordes suaves."),
    ("--gris", "Gris cálido", "#64645a", "Apoyo", "Texto secundario sobre fondos claros."),
    ("--gris-claro", "Gris claro", "#c9c7bb", "Apoyo", "Texto secundario sobre olivo."),
]
C = {nombre: HexColor(hx) for _, nombre, hx, _, _ in PALETA}
ARENA, HUESO, PIEDRA, CARBON, OLIVO = C["Arena"], C["Hueso"], C["Piedra"], C["Carbón"], C["Olivo"]
BARRO, BRASA, LLAMA, GRIS, GRIS_CLARO = C["Barro"], C["Brasa"], C["Llama"], C["Gris cálido"], C["Gris claro"]
LINEA = HexColor("#d6d1c5")
RESALTE = HexColor("#fde7b0")

# ---------------------------------------------------------------- Pendientes
PENDIENTES = [
    # elemento, valor provisional, quién decide o a quién consultar, estado
    ("Nombre de marca", "Aura Chimeneas (nombre de muestra)", "Familia · búsqueda y registro en el IMPI", "Por verificar"),
    ("Eslogan", "Fuego con intención", "Familia", "Provisional"),
    ("Logotipo", "Llama sobre bandeja en círculo (PNG)", "Familia · pedir versión vectorial a un diseñador", "Provisional"),
    ("Nombre del primer modelo", "Sin nombre", "Familia", "Por definir"),
    ("Medidas", "— × — × — cm", "Familia con el especialista", "Por definir"),
    ("Precio", "En estudio", "Familia con contador (kit, sección 8)", "Por definir"),
    ("Uso previsto", "Decorativo, sobre mesa, interior ventilado", "Especialista en aparatos térmicos", "Por confirmar"),
    ("Dominio y correo", "hola@[dominio].mx", "Familia · revisar disponibilidad", "Por definir"),
    ("WhatsApp Business", "+52 722 000 0000", "Familia", "Por definir"),
    ("Instagram y Facebook", "@[usuario]", "Familia · revisar disponibilidad", "Por definir"),
    ("Aviso de privacidad", "En preparación", "Abogado o especialista en privacidad", "Pendiente"),
    ("Fotos del producto", "Ilustraciones provisionales", "Familia, con el prototipo ya revisado", "Pendiente"),
]

# ---------------------------------------------------------------- Fuentes
for nombre, archivo in [
    ("Manrope", "Manrope-Regular.ttf"),
    ("Manrope-SemiBold", "Manrope-SemiBold.ttf"),
    ("Manrope-Bold", "Manrope-Bold.ttf"),
    ("DMSans", "DMSans-Regular.ttf"),
    ("DMSans-Medium", "DMSans-Medium.ttf"),
    ("DMSans-Italic", "DMSans-Italic.ttf"),
    ("Serif", "InstrumentSerif-Regular.ttf"),
    ("Serif-Italic", "InstrumentSerif-Italic.ttf"),
]:
    pdfmetrics.registerFont(TTFont(nombre, str(FUENTES / archivo)))

W, H = landscape(A4)
M = 48  # margen

def estilo(nombre, fuente="DMSans", tam=10.5, color=CARBON, interlinea=1.5, **kw):
    return ParagraphStyle(nombre, fontName=fuente, fontSize=tam, leading=tam * interlinea,
                          textColor=color, alignment=TA_LEFT, **kw)

P_TEXTO = estilo("texto")
P_GRIS = estilo("gris", color=GRIS)
P_PEQ = estilo("peq", tam=9, color=GRIS, interlinea=1.45)
P_PEQ_CLARO = estilo("peqclaro", tam=9, color=GRIS_CLARO, interlinea=1.45)
P_CELDA = estilo("celda", tam=9.5, interlinea=1.35)
P_CELDA_B = estilo("celdab", fuente="DMSans-Medium", tam=9.5, interlinea=1.35)
P_CELDA_G = estilo("celdag", tam=9, color=GRIS, interlinea=1.35)


def parrafo(c, texto, x, y_top, ancho, est=P_TEXTO):
    """Dibuja un párrafo con su borde superior en y_top. Devuelve la y inferior."""
    p = Paragraph(texto, est)
    _, alto = p.wrapOn(c, ancho, 1000)
    p.drawOn(c, x, y_top - alto)
    return y_top - alto


def texto(c, s, x, y, fuente="DMSans", tam=10, color=CARBON, espaciado=0):
    c.saveState()
    c.setFont(fuente, tam)
    c.setFillColor(color)
    if espaciado:
        t = c.beginText(x, y)
        t.setFont(fuente, tam)
        t.setCharSpace(espaciado)
        t.textOut(s)
        c.drawText(t)
    else:
        c.drawString(x, y, s)
    c.restoreState()


def etiqueta(c, s, x, y, color=GRIS, raya=BARRO):
    c.setStrokeColor(raya)
    c.setLineWidth(0.8)
    c.line(x, y + 3, x + 20, y + 3)
    texto(c, s.upper(), x + 28, y, "DMSans-Medium", 7.5, color, espaciado=1.2)


def fondo(c, color):
    c.setFillColor(color)
    c.rect(0, 0, W, H, stroke=0, fill=1)


def pie(c, n, oscuro=False):
    col = GRIS_CLARO if oscuro else GRIS
    c.setStrokeColor(HexColor("#5b5e4e") if oscuro else LINEA)
    c.setLineWidth(0.5)
    c.line(M, 34, W - M, 34)
    texto(c, "AURA CHIMENEAS · MANUAL DE MARCA", M, 20, "DMSans-Medium", 7, col, espaciado=1)
    texto(c, "Marca de muestra · documento de trabajo", W / 2 - 75, 20, "DMSans", 7, col)
    c.setFont("Serif-Italic", 11)
    c.setFillColor(BRASA if oscuro else BARRO)
    c.drawRightString(W - M, 19, f"{n:02d}")


def titulo(c, linea1, cursiva, y, x=M, tam=34, color=CARBON, acento=BARRO):
    c.saveState()
    c.setFont("Manrope", tam)
    c.setFillColor(color)
    t = c.beginText(x, y)
    t.setFont("Manrope", tam)
    t.setCharSpace(-tam * 0.04)
    t.textOut(linea1 + " ")
    t.setFont("Serif-Italic", tam * 1.05)
    t.setCharSpace(0)
    t.setFillColor(acento)
    t.textOut(cursiva)
    c.drawText(t)
    c.restoreState()


def encabezado(c, n, eti, linea1, cursiva, oscuro=False):
    etiqueta(c, f"{n:02d} · {eti}", M, H - 62, GRIS_CLARO if oscuro else GRIS, BRASA if oscuro else BARRO)
    titulo(c, linea1, cursiva, H - 108, color=ARENA if oscuro else CARBON, acento=BRASA if oscuro else BARRO)


# ---------------------------------------------------------------- Ilustración
def _bezier(p, puntos):
    p.moveTo(*puntos[0])
    for i in range(1, len(puntos), 3):
        p.curveTo(*puntos[i], *puntos[i + 1], *puntos[i + 2])
    p.close()


LLAMA_GRANDE = [(200, 206), (150, 201), (150, 152), (178, 121), (195, 101), (190, 76), (205, 50),
                (215, 81), (246, 101), (241, 151), (239, 186), (226, 204), (200, 206)]
LLAMA_NUCLEO = [(200, 206), (179, 201), (177, 171), (192, 151), (200, 141), (200, 126), (206, 113),
                (214, 136), (228, 151), (224, 179), (222, 196), (212, 205), (200, 206)]
LLAMA_IZQ = [(158, 206), (141, 199), (143, 176), (156, 162), (160, 176), (171, 181), (171, 194),
             (171, 202), (165, 206), (158, 206)]
LLAMA_DER = [(240, 206), (229, 201), (230, 186), (239, 176), (242, 186), (250, 189), (250, 198),
             (250, 203), (246, 206), (240, 206)]
PIEDRAS = [(96, 205, 15, 6, "#d8d1c3"), (123, 207, 12, 5, "#a59b8a"), (147, 204, 13, 6, "#c4bba9"),
           (170, 208, 10, 4, "#8d8574"), (231, 208, 10, 4, "#c4bba9"), (254, 205, 13, 6, "#8d8574"),
           (279, 207, 14, 6, "#d8d1c3"), (305, 204, 11, 5, "#a59b8a")]


def chimenea(c, x, y, ancho, resplandor=True):
    """Dibuja la chimenea de mesa (lienzo original 400 × 260) con esquina inferior izquierda en (x, y)."""
    s = ancho / 400
    c.saveState()
    c.translate(x, y + 260 * s)
    c.scale(s, -s)
    c.setFillColor(CARBON)
    c.setFillAlpha(0.18)
    c.ellipse(14, 245, 386, 259, stroke=0, fill=1)
    if resplandor:
        for r, a in [(130, .08), (100, .1), (70, .12)]:
            c.setFillColor(LLAMA)
            c.setFillAlpha(a)
            c.ellipse(200 - r, 196 - r * .38, 200 + r, 196 + r * .38, stroke=0, fill=1)
    c.setFillAlpha(1)

    def poligono(puntos, color):
        p = c.beginPath()
        p.moveTo(*puntos[0])
        for pt in puntos[1:]:
            p.lineTo(*pt)
        p.close()
        c.setFillColor(HexColor(color))
        c.drawPath(p, stroke=0, fill=1)

    poligono([(62, 196), (338, 196), (372, 214), (28, 214)], "#3a3b33")
    poligono([(92, 199), (308, 199), (330, 210), (70, 210)], "#1f201b")
    c.saveState()
    p = c.beginPath()
    p.rect(28, 214, 344, 30)
    c.clipPath(p, stroke=0, fill=0)
    c.linearGradient(28, 0, 372, 0, [HexColor("#2b2c26"), HexColor("#4a4b43"), HexColor("#2b2c26")], [0, .5, 1])
    c.restoreState()
    c.setFillColor(CARBON)
    c.rect(48, 244, 26, 7, stroke=0, fill=1)
    c.rect(326, 244, 26, 7, stroke=0, fill=1)
    for cx, cy, rx, ry, col in PIEDRAS:
        c.setFillColor(HexColor(col))
        c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, stroke=0, fill=1)

    def llama(puntos, colores, y0, y1):
        c.saveState()
        p = c.beginPath()
        _bezier(p, puntos)
        c.clipPath(p, stroke=0, fill=0)
        c.linearGradient(0, y0, 0, y1, [HexColor(h) for h in colores], [0, .45, 1])
        c.restoreState()

    llama(LLAMA_IZQ, ["#fbe3a7", "#e9873f", "#b5603c"], 206, 160)
    llama(LLAMA_DER, ["#fbe3a7", "#e9873f", "#b5603c"], 206, 174)
    llama(LLAMA_GRANDE, ["#fbe3a7", "#e9873f", "#a9583a"], 206, 50)
    llama(LLAMA_NUCLEO, ["#fff6dc", "#f6c06c", "#ec9a4c"], 206, 112)
    c.restoreState()


# ---------------------------------------------------------------- Utilidades de color
def luminancia(hx):
    v = [int(hx.lstrip("#")[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def rgb(hx):
    return ", ".join(str(int(hx.lstrip("#")[i:i + 2], 16)) for i in (0, 2, 4))


def tabla(c, datos, anchos, x, y_top, encabezado_fondo=PIEDRA, resaltar_col=None):
    t = Table(datos, colWidths=anchos)
    estilo_t = [
        ("BACKGROUND", (0, 0), (-1, 0), encabezado_fondo),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINEA),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]
    if resaltar_col is not None:
        estilo_t.append(("BACKGROUND", (resaltar_col, 1), (resaltar_col, -1), RESALTE))
    t.setStyle(TableStyle(estilo_t))
    _, alto = t.wrapOn(c, W, H)
    t.drawOn(c, x, y_top - alto)
    return y_top - alto


# ================================================================= Páginas
def portada(c):
    fondo(c, ARENA)
    c.setFillColor(PIEDRA)
    c.rect(W * 0.52, 0, W * 0.48, H, stroke=0, fill=1)
    c.setFillColor(HexColor("#cdbfa8"))
    c.rect(W * 0.52, 0, W * 0.48, 120, stroke=0, fill=1)
    chimenea(c, W * 0.52 + 20, 96, W * 0.48 - 40)
    c.drawImage(str(ASSETS / "logo-oscuro.png"), M, H - 110, 56, 56, mask="auto")
    texto(c, "AURA", M + 68, H - 88, "Manrope-Bold", 13, CARBON, espaciado=2)
    texto(c, "CHIMENEAS", M + 112, H - 88, "Manrope", 13, CARBON, espaciado=1.4)
    etiqueta(c, "Manual de marca", M, H - 230)
    c.setFont("Manrope", 58)
    c.setFillColor(CARBON)
    t = c.beginText(M - 3, H - 300)
    t.setFont("Manrope", 58)
    t.setCharSpace(-2.4)
    t.textLine("Fuego")
    t.setFont("Serif-Italic", 64)
    t.setCharSpace(0)
    t.setFillColor(BARRO)
    t.textLine("con intención.")
    c.drawText(t)
    t2 = c.beginText(0, 0)
    t2.setCharSpace(0)
    c.drawText(t2)
    parrafo(c, "Guía de colores, tipografía, logotipo, tono y pendientes para el proyecto de "
               "chimeneas decorativas de mesa desde Metepec, Estado de México.", M, H - 400, 300, P_GRIS)
    texto(c, VERSION, M, 70, "DMSans-Medium", 9, CARBON)
    texto(c, "Marca de muestra · documento de trabajo, no es un registro oficial.", M, 56, "DMSans", 9, GRIS)


def indice(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Cómo usar este manual", "Una guía", "para decidir juntos.")
    y = parrafo(c, "Este manual reúne las decisiones visuales de la marca para que todo lo que hagamos "
                   "(página web, redes sociales, tarjetas, etiquetas, empaques) se vea como una misma familia. "
                   "La marca todavía está en desarrollo: algunas cosas ya están definidas y otras son de muestra.",
                M, H - 150, 360, P_TEXTO)
    y = parrafo(c, "Lo que aparece <font backColor='#fde7b0'>&nbsp;resaltado en amarillo&nbsp;</font> es un "
                   "<b>pendiente</b>: un dato provisional que hay que decidir o confirmar. La lista completa está "
                   "en la página 11. En la página web, el botón «Resaltar pendientes» marca lo mismo.",
                M, y - 12, 360, P_TEXTO)
    parrafo(c, "Los colores y tipografías de este manual son los mismos del archivo "
               "<font name='DMSans-Medium'>sitio-muestra-metepec/styles.css</font>. Si uno cambia, hay que "
               "cambiar el otro.", M, y - 12, 360, P_GRIS)
    secciones = [
        ("03", "La marca", "Qué somos y cómo nos sentimos."),
        ("04", "Logotipo", "Versiones, espacio y usos incorrectos."),
        ("05", "Paleta de color", "Los once colores y su uso."),
        ("06", "Combinaciones", "Qué texto va sobre qué fondo."),
        ("07", "Tipografía", "Tres letras con un papel cada una."),
        ("08", "Voz y tono", "Qué decimos y qué evitamos."),
        ("09", "Imágenes", "Ilustración provisional y reglas para fotos."),
        ("10", "Elementos web", "Botones, etiquetas y avisos."),
        ("11", "Pendientes", "Lo que falta decidir y quién lo decide."),
        ("12", "Notas", "Espacio para anotar decisiones."),
    ]
    x0, y0 = W / 2 + 30, H - 150
    for i, (num, nombre, desc) in enumerate(secciones):
        yy = y0 - i * 36
        c.setStrokeColor(LINEA)
        c.setLineWidth(0.5)
        c.line(x0, yy - 14, W - M, yy - 14)
        c.setFont("Serif-Italic", 15)
        c.setFillColor(BARRO)
        c.drawString(x0, yy, num)
        texto(c, nombre, x0 + 36, yy, "Manrope-SemiBold", 11.5, CARBON)
        texto(c, desc, x0 + 170, yy, "DMSans", 9.5, GRIS)
    pie(c, n)


def la_marca(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "La marca", "Un objeto para", "hacer pausa.")
    parrafo(c, "Aura Chimeneas es un proyecto familiar que diseña y arma, en series pequeñas, una chimenea "
               "decorativa de mesa con piedra de río, acero y una llama real de bioetanol. Empezamos en Metepec "
               "y el Valle de Toluca, después todo México.", M, H - 150, 330, P_TEXTO)
    y = H - 260
    filas = [("Para quién", "Familias que cuidan el diseño de su casa, diseñadores de interiores y "
                            "negocios con ambiente (restaurantes, hoteles, tiendas de diseño)."),
             ("Qué ofrecemos", "Una pieza bonita que reúne a la gente alrededor de la mesa. Es decorativa: "
                               "no es calefacción."),
             ("Nuestra promesa", "Primero hacerlo bien. Nada se vende antes de que especialistas revisen "
                                 "el producto completo.")]
    for k, v in filas:
        c.setStrokeColor(LINEA)
        c.line(M, y + 4, M + 330, y + 4)
        texto(c, k.upper(), M, y - 12, "DMSans-Medium", 7.5, GRIS, espaciado=1)
        y = parrafo(c, v, M + 100, y - 4, 230, P_CELDA) - 12
    etiqueta(c, "Personalidad", W / 2 + 20, H - 150)
    rasgos = [("Serena", "Calma, espacio en blanco, una sola llama. Nada de prisa ni de gritos."),
              ("Natural", "Materiales reales de la región: piedra de río, acero, tonos de barro."),
              ("Cuidadosa", "La seguridad va primero y se dice con claridad, sin miedo ni exageración."),
              ("Cercana", "Hablamos de tú, como una familia de Metepec que platica con sus vecinos.")]
    x0 = W / 2 + 20
    ancho = (W - M - x0 - 16) / 2
    for i, (r, d) in enumerate(rasgos):
        cx = x0 + (i % 2) * (ancho + 16)
        cy = H - 180 - (i // 2) * 150
        c.setFillColor(HUESO)
        c.setStrokeColor(LINEA)
        c.rect(cx, cy - 130, ancho, 130, stroke=1, fill=1)
        c.setFont("Serif-Italic", 26)
        c.setFillColor(BARRO)
        c.drawString(cx + 16, cy - 40, r)
        parrafo(c, d, cx + 16, cy - 56, ancho - 32, P_CELDA_G)
    c.setFillColor(RESALTE)
    c.rect(x0, 60, W - M - x0, 26, stroke=0, fill=1)
    texto(c, "Eslogan provisional: «Fuego con intención»", x0 + 10, 69, "DMSans-Medium", 9.5, CARBON)
    pie(c, n)


def logotipo(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Logotipo", "Una llama", "sobre la mesa.")
    parrafo(c, "El símbolo muestra la pieza tal como es: una bandeja baja con una llama tranquila, dentro "
               "de un círculo. Junto al símbolo va el nombre en Manrope, «AURA» en negrita y «CHIMENEAS» "
               "en regular, ambos en mayúsculas con letras separadas.", M, H - 150, 330, P_GRIS)
    # Tres versiones
    cajas = [(ARENA, "logo-oscuro.png", CARBON, "Sobre arena o hueso", "Versión principal."),
             (OLIVO, "logo-claro.png", ARENA, "Sobre olivo o carbón", "Versión clara."),
             (BARRO, "logo-claro.png", ARENA, "Sobre barro", "Solo en piezas especiales.")]
    ancho = (W - 2 * M - 32) / 3
    for i, (bg, img, fg, t1, t2) in enumerate(cajas):
        x = M + i * (ancho + 16)
        y = 210
        c.setFillColor(bg)
        c.setStrokeColor(LINEA)
        c.rect(x, y, ancho, 150, stroke=1 if bg == ARENA else 0, fill=1)
        c.drawImage(str(ASSETS / img), x + 24, y + 47, 56, 56, mask="auto")
        texto(c, "AURA", x + 92, y + 70, "Manrope-Bold", 13, fg, espaciado=2)
        texto(c, "CHIMENEAS", x + 136, y + 70, "Manrope", 13, fg, espaciado=1.4)
        texto(c, t1, x, y - 18, "DMSans-Medium", 9.5, CARBON)
        texto(c, t2, x, y - 31, "DMSans", 9, GRIS)
    # Reglas
    reglas_si = ["Dejar alrededor un espacio libre igual a media altura del círculo.",
                 "Tamaño mínimo: 15 mm impreso o 32 px en pantalla.",
                 "Usar los archivos de sitio-muestra-metepec/assets (logo-oscuro.png y logo-claro.png)."]
    reglas_no = ["Estirar, girar o deformar el símbolo.",
                 "Cambiarle el color a barro, llama u otros tonos.",
                 "Ponerlo sobre fotos con mucho detalle o agregarle sombras."]
    for col, (tit, items, color) in enumerate([("Sí", reglas_si, CARBON), ("No", reglas_no, BARRO)]):
        x = M + col * (W / 2 - 20)
        c.setFont("Serif-Italic", 18)
        c.setFillColor(color)
        c.drawString(x, 140, tit)
        yy = 152
        for it in items:
            yy = parrafo(c, "· " + it, x + 34, yy, W / 2 - 110, P_CELDA) - 5
    pie(c, n)


def paleta(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Paleta de color", "Los colores", "de la tierra.")
    parrafo(c, "Once colores tomados de la piedra de río, el barro de Metepec y el olivo de los campos. "
               "La mayor parte de cada pieza es arena; el barro aparece poco, como acento.",
            W / 2 + 20, H - 92, W / 2 - 20 - M, P_GRIS)
    grupos = ["Base", "Acento", "Apoyo"]
    y = H - 150
    for g in grupos:
        filas = [p for p in PALETA if p[3] == g]
        texto(c, g.upper(), M, y, "DMSans-Medium", 7.5, GRIS, espaciado=1.2)
        y -= 10
        ancho = (W - 2 * M - 4 * 12) / 5
        for i, (token, nombre, hx, _, uso) in enumerate(filas):
            x = M + i * (ancho + 12)
            c.setFillColor(HexColor(hx))
            c.setStrokeColor(LINEA)
            c.rect(x, y - 40, ancho, 40, stroke=1, fill=1)
            texto(c, nombre, x, y - 54, "Manrope-SemiBold", 10, CARBON)
            texto(c, f"{hx.upper()}  ·  RGB {rgb(hx)}", x, y - 66, "DMSans", 7.5, GRIS)
            texto(c, f"CSS {token}", x, y - 76, "DMSans", 7.5, GRIS)
            parrafo(c, uso, x, y - 80, ancho, estilo("u", tam=8, color=CARBON, interlinea=1.35))
        y -= 128
    pie(c, n)


def combinaciones(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Combinaciones", "Que se lea", "bien siempre.")
    parrafo(c, "Cada texto debe leerse con facilidad, también para personas mayores. Medimos el contraste "
               "(qué tanto se distingue el texto del fondo): para texto normal pedimos 4.5 o más; para títulos "
               "grandes basta 3.", M, H - 150, 300, P_GRIS)
    pares = [("Carbón", "Arena", "Texto principal"), ("Gris cálido", "Arena", "Texto secundario"),
             ("Barro", "Arena", "Enlaces y cursivas"), ("Arena", "Olivo", "Texto sobre bloques oscuros"),
             ("Gris claro", "Olivo", "Secundario sobre olivo"), ("Hueso", "Barro", "Botón especial"),
             ("Hueso", "Carbón", "Botón principal"), ("Brasa", "Olivo", "Solo títulos grandes")]
    hx = {nombre: h for _, nombre, h, _, _ in PALETA}
    x0 = W / 2 - 40
    ancho = (W - M - x0 - 3 * 10) / 4
    for i, (fg, bg, uso) in enumerate(pares):
        x = x0 + (i % 4) * (ancho + 10)
        y = H - 150 - (i // 4) * 170
        r = contraste(hx[fg], hx[bg])
        c.setFillColor(HexColor(hx[bg]))
        c.setStrokeColor(LINEA)
        c.rect(x, y - 110, ancho, 110, stroke=1 if bg == "Arena" else 0, fill=1)
        c.setFont("Manrope", 26)
        c.setFillColor(HexColor(hx[fg]))
        c.drawString(x + 12, y - 44, "Aa")
        texto(c, f"{fg} sobre {bg.lower()}", x + 12, y - 70, "DMSans-Medium", 7.5, HexColor(hx[fg]))
        texto(c, f"Contraste {r:.1f}", x + 12, y - 92, "DMSans", 8, HexColor(hx[fg]))
        ok = r >= 4.5
        texto(c, ("Apto para todo texto" if ok else "Solo texto grande"), x, y - 126,
              "DMSans-Medium", 8, CARBON if ok else BARRO)
        texto(c, uso, x, y - 138, "DMSans", 8, GRIS)
    c.setFillColor(HUESO)
    c.setStrokeColor(LINEA)
    c.rect(M, 70, 300, 92, stroke=1, fill=1)
    texto(c, "Evitar", M + 14, 140, "Serif-Italic", 18, BARRO)
    parrafo(c, "Barro sobre olivo, llama como color de texto, gris claro sobre arena y texto sobre la "
               "llama de la ilustración.", M + 14, 128, 272, P_CELDA)
    pie(c, n)


def tipografia(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Tipografía", "Tres letras,", "un papel cada una.")
    fuentes = [
        ("Manrope", "Manrope", "Títulos", "El fuego, en su forma más serena.",
         "Regular para títulos grandes con letras un poco juntas; negrita solo en «AURA»."),
        ("DMSans", "DM Sans", "Textos", "Una pieza que reúne a la familia.",
         "Para párrafos, botones, formularios y etiquetas. Mínimo 16 px en pantalla y 10 pt impreso."),
        ("Serif-Italic", "Instrument Serif cursiva", "Acento", "con intención.",
         "Una o dos palabras dentro de un título, números de pasos y frases cortas. Nunca párrafos."),
    ]
    y = H - 150
    for fuente, nombre, papel, muestra, regla in fuentes:
        c.setStrokeColor(LINEA)
        c.line(M, y, W - M, y)
        texto(c, papel.upper(), M, y - 20, "DMSans-Medium", 7.5, BARRO, espaciado=1.2)
        texto(c, nombre, M, y - 38, "Manrope-SemiBold", 11, CARBON)
        parrafo(c, regla, M, y - 46, 200, P_PEQ)
        c.setFont(fuente, 30)
        c.setFillColor(BARRO if fuente == "Serif-Italic" else CARBON)
        c.drawString(M + 240, y - 50, muestra)
        c.setFont(fuente, 11)
        c.setFillColor(GRIS)
        c.drawString(M + 240, y - 74, "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ  abcdefghijklmnñopqrstuvwxyz  0123456789  ¿?¡!")
        y -= 118
    texto(c, "ESCALA EN PANTALLA", M, 70, "DMSans-Medium", 7.5, GRIS, espaciado=1.2)
    escala = "Título principal 50–96 px · Títulos 38–64 px · Destacado 22–26 px · Texto grande 19 px · " \
             "Texto 16 px · Pequeño 14 px · Etiquetas 12 px"
    texto(c, escala, M, 55, "DMSans", 9, CARBON)
    texto(c, "Las tres son gratuitas (Google Fonts, licencia OFL). Copias en marca/fuentes.",
          W - M - 330, 70, "DMSans", 8, GRIS)
    pie(c, n)


def voz(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Voz y tono", "Hablar claro,", "sin prometer de más.")
    parrafo(c, "Escribimos como una familia de Metepec que platica con sus vecinos: de tú, con frases "
               "cortas y palabras sencillas. Somos honestos sobre la etapa del proyecto y nunca exageramos "
               "sobre la seguridad.", M, H - 150, 220, P_GRIS)
    datos = [[Paragraph("Decimos", P_CELDA_B), Paragraph("Evitamos", P_CELDA_B), Paragraph("Por qué", P_CELDA_B)]]
    filas = [
        ("«Concepto en desarrollo»", "«Ya disponible», «Últimas piezas»", "Aún no está aprobado para vender."),
        ("«Quiero recibir noticias»", "«Comprar», «Agregar al carrito»", "No cobramos antes de terminar la revisión."),
        ("«Chimenea decorativa de mesa»", "«Calienta tu casa», «calefacción»", "Es decorativa, no para calentar."),
        ("«Quemador certificado para bioetanol»", "«Hazla tú mismo», «fácil de armar»", "El quemador nunca se improvisa."),
        ("«Revisada por especialistas» (cuando sea cierto)", "«100 % segura», «sin riesgos»", "Una llama real siempre pide cuidado."),
        ("«Hecha en Metepec, en series pequeñas»", "«Importada», «producción masiva»", "Es lo que nos hace distintos."),
        ("«Llama real, pequeña y tranquila»", "«Fuego espectacular», «llamas enormes»", "La marca es serena."),
    ]
    for a, b, r in filas:
        datos.append([Paragraph(a, P_CELDA), Paragraph(b, estilo("ev", tam=9.5, color=BARRO, interlinea=1.35)),
                      Paragraph(r, P_CELDA_G)])
    tabla(c, datos, [185, 170, 160], W - M - 515, H - 150)
    pie(c, n)


def imagenes(c, n):
    fondo(c, OLIVO)
    encabezado(c, n, "Imágenes", "Primero dibujos,", "después fotos reales.", oscuro=True)
    c.setFillColor(HexColor("#2b2c26"))
    c.rect(W / 2 + 10, 60, W / 2 - 10 - M, H - 210, stroke=0, fill=1)
    c.setFillColor(HexColor("#3a3b31"))
    c.rect(W / 2 + 10, 60, W / 2 - 10 - M, 80, stroke=0, fill=1)
    chimenea(c, W / 2 + 40, 110, W / 2 - 70 - M)
    texto(c, "Ilustración provisional (la misma de la página web)", W / 2 + 22, 70, "DMSans", 8, GRIS_CLARO)
    y = parrafo(c, "Mientras no exista un prototipo revisado, usamos esta ilustración propia en lugar de fotos. "
                   "No usamos fotos de chimeneas de otras marcas ni de tiendas en internet: no son nuestras y "
                   "confunden a quien las ve.", M, H - 150, 320, estilo("io", color=ARENA))
    texto(c, "CUANDO HAYA FOTOS", M, y - 30, "DMSans-Medium", 7.5, BRASA, espaciado=1.2)
    reglas = ["Luz natural y cálida, de preferencia al atardecer.",
              "Fondos sencillos: madera, piedra, lino, paredes claras.",
              "La pieza siempre sobre una mesa estable, lejos de cortinas, plantas y objetos que se quemen.",
              "Personas cerca pero a distancia segura; nunca niños ni mascotas junto a la llama.",
              "Nunca mostrar cómo se rellena el combustible con la llama encendida.",
              "Fotos propias o con permiso por escrito."]
    y -= 40
    for r in reglas:
        y = parrafo(c, "· " + r, M, y, 320, estilo("ir", tam=9.5, color=GRIS_CLARO, interlinea=1.4)) - 5
    pie(c, n, oscuro=True)


def elementos(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Elementos web", "Piezas que", "se repiten.")
    # Barra de aviso
    texto(c, "BARRA DE AVISO · siempre arriba mientras no se venda", M, H - 150, "DMSans-Medium", 7.5, GRIS, espaciado=1)
    c.setFillColor(OLIVO)
    c.rect(M, H - 190, W - 2 * M, 26, stroke=0, fill=1)
    t = "CONCEPTO EN DESARROLLO  ·  AÚN NO DISPONIBLE PARA LA VENTA"
    c.setFont("DMSans-Medium", 8)
    c.setFillColor(ARENA)
    c.drawCentredString(W / 2, H - 180, t)
    # Botones
    y = H - 240
    texto(c, "BOTONES", M, y, "DMSans-Medium", 7.5, GRIS, espaciado=1)
    c.setFillColor(CARBON)
    c.rect(M, y - 50, 170, 34, stroke=0, fill=1)
    texto(c, "Quiero recibir noticias  →", M + 16, y - 37, "DMSans-Medium", 9.5, HUESO)
    texto(c, "Principal: carbón; al pasar el cursor, barro.", M, y - 66, "DMSans", 8, GRIS)
    c.setStrokeColor(CARBON)
    c.setLineWidth(0.8)
    c.rect(M + 230, y - 50, 150, 34, stroke=1, fill=0)
    texto(c, "Seguir el proyecto  →", M + 246, y - 37, "DMSans-Medium", 9.5, CARBON)
    texto(c, "Secundario: solo borde.", M + 230, y - 66, "DMSans", 8, GRIS)
    texto(c, "Ver cómo está pensada  →", M + 440, y - 37, "DMSans-Medium", 9.5, BARRO)
    c.setStrokeColor(BARRO)
    c.line(M + 440, y - 42, M + 560, y - 42)
    texto(c, "Enlace: barro, subrayado.", M + 440, y - 66, "DMSans", 8, GRIS)
    # Etiqueta y pasos
    y = H - 350
    texto(c, "ETIQUETAS Y ESTADOS", M, y, "DMSans-Medium", 7.5, GRIS, espaciado=1)
    etiqueta(c, "Materiales e inspiración", M, y - 30)
    for i, (s, activo) in enumerate([("EN CURSO", True), ("SIGUIENTE", False), ("PENDIENTE", False)]):
        x = M + 230 + i * 100
        c.setFillColor(CARBON if activo else ARENA)
        c.setStrokeColor(CARBON if activo else LINEA)
        c.rect(x, y - 36, 84, 20, stroke=1, fill=1)
        c.setFont("DMSans-Medium", 7.5)
        c.setFillColor(HUESO if activo else GRIS)
        c.drawCentredString(x + 42, y - 29, s)
    # Pendiente
    y = H - 420
    texto(c, "MARCA DE PENDIENTE", M, y, "DMSans-Medium", 7.5, GRIS, espaciado=1)
    c.setFillColor(RESALTE)
    c.rect(M, y - 36, 118, 20, stroke=0, fill=1)
    c.setStrokeColor(LLAMA)
    c.setLineWidth(1.5)
    c.line(M, y - 36, M + 118, y - 36)
    texto(c, "— × — × — cm", M + 8, y - 29, "DMSans", 10, CARBON)
    parrafo(c, "En la web, el texto pendiente lleva un subrayado punteado; con «Resaltar pendientes» se pinta "
               "de amarillo como aquí.", M + 140, y - 14, 330, P_PEQ)
    # Aviso de seguridad
    y = H - 480
    c.setFillColor(HUESO)
    c.rect(M, y - 50, 420, 44, stroke=0, fill=1)
    c.setFillColor(BARRO)
    c.rect(M, y - 50, 3, 44, stroke=0, fill=1)
    parrafo(c, "<font name='DMSans-Medium'>Primero la seguridad.</font> El quemador será de un fabricante "
               "especializado. La pieza completa se revisará antes de mostrarla encendida o venderla.",
            M + 14, y - 12, 395, P_CELDA_G)
    texto(c, "Aviso de seguridad: borde de barro a la izquierda.", M + 440, y - 30, "DMSans", 8, GRIS)
    pie(c, n)


def pendientes(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Pendientes", "Lo que falta", "decidir.")
    parrafo(c, "Cuando se decida algo, anótenlo en la página de notas y avisen para actualizar la web y "
               "este manual.", W - M - 300, H - 92, 300, P_GRIS)
    datos = [[Paragraph(h, P_CELDA_B) for h in ("Elemento", "Valor provisional", "Quién decide o a quién consultar", "Estado")]]
    for e, v, q, s in PENDIENTES:
        datos.append([Paragraph(e, P_CELDA_B), Paragraph(v, P_CELDA), Paragraph(q, P_CELDA_G),
                      Paragraph(s, estilo("st", fuente="DMSans-Medium", tam=9, color=BARRO))])
    tabla(c, datos, [150, 230, 270, 96], M, H - 135, resaltar_col=1)
    pie(c, n)


def notas(c, n):
    fondo(c, ARENA)
    encabezado(c, n, "Notas", "Decisiones", "de la familia.")
    cols = [("Fecha", 80), ("Qué decidimos", 330), ("Quién", 120), ("¿Ya se cambió en la web y el manual?", 216)]
    x = M
    y = H - 150
    for t, w in cols:
        texto(c, t.upper(), x, y, "DMSans-Medium", 7.5, GRIS, espaciado=1)
        x += w
    c.setStrokeColor(LINEA)
    c.setLineWidth(0.6)
    for i in range(11):
        yy = y - 16 - i * 34
        c.line(M, yy, W - M, yy)
    pie(c, n)


def main():
    from reportlab.pdfgen import canvas

    c = canvas.Canvas(str(SALIDA), pagesize=(W, H))
    c.setTitle("Manual de marca · Aura Chimeneas")
    c.setAuthor("Proyecto Aura Chimeneas")
    c.setSubject("Colores, tipografía, logotipo, tono y pendientes de la marca (versión de trabajo)")
    paginas = [portada, indice, la_marca, logotipo, paleta, combinaciones, tipografia, voz,
               imagenes, elementos, pendientes, notas]
    for i, pagina in enumerate(paginas, start=1):
        if i == 1:
            pagina(c)
        else:
            pagina(c, i)
        c.showPage()
    c.save()
    print(f"PDF generado: {SALIDA.relative_to(RAIZ)} ({len(paginas)} páginas)")


if __name__ == "__main__":
    main()
