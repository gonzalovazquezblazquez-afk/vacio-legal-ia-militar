"""Genera el documento PDF para LinkedIn (12 páginas de 1080 x 1350, formato 4:5).

    .venv/bin/python linkedin/crear_carrusel.py
"""

from pathlib import Path

from fpdf import FPDF

CARPETA = Path(__file__).parent
IMAGENES = CARPETA / "imagenes"
FUENTES = CARPETA.parent / "fuentes"
DESTINO = CARPETA / "vacio_legal_ia_militar_linkedin.pdf"

ANCHO, ALTO = 1080, 1350
MARGEN = 90
TINTA = (28, 36, 48)
SUAVE = (85, 97, 112)
PAPEL = (246, 247, 249)
ACENTO = (122, 46, 46)
BLANCO = (255, 255, 255)
VERDE = (38, 115, 77)
AMBAR = (138, 98, 0)
GRIS = (110, 118, 128)
AUTOR = "Gonzalo Vázquez Blázquez"
TOTAL = 12


class Carrusel(FPDF):
    def __init__(self):
        super().__init__(unit="pt", format=(ANCHO, ALTO))
        self.set_auto_page_break(False)
        self.set_margins(MARGEN, MARGEN, MARGEN)
        self.add_font("DejaVu", "", FUENTES / "DejaVuSans.ttf")
        self.add_font("DejaVu", "B", FUENTES / "DejaVuSans-Bold.ttf")
        self.set_title("El vacío legal de la IA militar")
        self.set_author(AUTOR)

    def texto(self, t, size, *, bold=False, color=TINTA, alto=None, ancho=None, x=None, align="L"):
        self.set_font("DejaVu", "B" if bold else "", size)
        self.set_text_color(*color)
        self.set_x(MARGEN if x is None else x)
        self.multi_cell(ancho or (ANCHO - 2 * MARGEN), alto or size * 1.25, t, align=align,
                        new_x="LMARGIN", new_y="NEXT")

    def pagina(self, numero, etiqueta, titulo):
        self.add_page()
        self.set_fill_color(*PAPEL)
        self.rect(0, 0, ANCHO, ALTO, "F")
        self.set_fill_color(*ACENTO)
        self.rect(0, 0, ANCHO, 14, "F")
        self.set_y(MARGEN + 40)
        self.texto(etiqueta.upper(), 30, bold=True, color=ACENTO)
        self.ln(40)
        self.texto(titulo, 84, bold=True, alto=100)
        self.ln(60)
        self.pie(numero)

    def pie(self, numero, color=SUAVE, linea=(214, 219, 226)):
        y = self.get_y()
        self.set_draw_color(*linea)
        self.set_line_width(2)
        self.line(MARGEN, ALTO - 120, ANCHO - MARGEN, ALTO - 120)
        self.set_font("DejaVu", "", 28)
        self.set_text_color(*color)
        self.set_xy(MARGEN, ALTO - 100)
        self.cell(600, 40, AUTOR)
        self.set_xy(ANCHO - MARGEN - 200, ALTO - 100)
        self.cell(200, 40, f"{numero}/{TOTAL}", align="R")
        self.set_y(y)

    def fila(self, etiqueta, color, texto, size=46):
        """Una fila con una etiqueta de color a la izquierda (para comparar usos o actores)."""
        y = self.get_y()
        ancho_etiqueta = 330
        self.set_fill_color(*color)
        self.set_text_color(*BLANCO)
        tam = 30
        self.set_font("DejaVu", "B", tam)
        while self.get_string_width(etiqueta) > ancho_etiqueta - 24:  # que la etiqueta quepa en su caja
            tam -= 1
            self.set_font("DejaVu", "B", tam)
        self.set_xy(MARGEN, y)
        self.cell(ancho_etiqueta, 72, etiqueta, fill=True, align="C")
        self.set_xy(MARGEN + ancho_etiqueta + 30, y + 6)
        self.set_font("DejaVu", "", size)
        self.set_text_color(*TINTA)
        self.multi_cell(ANCHO - 2 * MARGEN - ancho_etiqueta - 30, size * 1.25, texto, align="L",
                        new_x="LMARGIN", new_y="NEXT")
        self.set_y(max(self.get_y(), y + 72) + 44)


def portada(pdf: Carrusel):
    pdf.add_page()
    pdf.set_fill_color(*TINTA)
    pdf.rect(0, 0, ANCHO, ALTO, "F")
    # Foto de Alex Karp a la derecha
    foto_x, foto_y, foto_ancho = 640, 90, 350
    pdf.image(str(IMAGENES / "karp.jpg"), x=foto_x, y=foto_y, w=foto_ancho)
    pdf.set_font("DejaVu", "", 18)
    pdf.set_text_color(170, 178, 190)
    pdf.set_xy(foto_x, foto_y + foto_ancho * 1177 / 942 + 8)
    pdf.multi_cell(foto_ancho, 22, "Alex Karp, CEO de Palantir.\nFoto: UK Government, CC BY 2.0 (Wikimedia Commons)",
                   align="L")
    # Título
    pdf.set_y(110)
    pdf.texto("EL VACÍO LEGAL DE LA IA MILITAR", 28, bold=True, color=(224, 154, 143), ancho=500)
    pdf.ln(30)
    pdf.texto("Mismo software.\nTres leyes.", 84, bold=True, color=BLANCO, alto=100, ancho=520)
    pdf.ln(40)
    pdf.texto("El caso Palantir, la ONU y la Unión Europea", 40, color=(214, 220, 228), alto=52, ancho=520)
    # Banda blanca con los logos
    banda_y = 840
    pdf.set_fill_color(*BLANCO)
    pdf.rect(0, banda_y, ANCHO, 230, "F")
    pdf.image(str(IMAGENES / "palantir.png"), x=MARGEN, y=banda_y + 88, w=330)
    pdf.image(str(IMAGENES / "onu.png"), x=560, y=banda_y + 45, h=140)
    pdf.image(str(IMAGENES / "ue.png"), x=780, y=banda_y + 55, h=120)
    # Autor y aviso
    pdf.set_y(1110)
    pdf.texto(f"{AUTOR} · Grado en Derecho, Universidad de Sevilla", 30, bold=True, color=BLANCO)
    pdf.ln(14)
    pdf.texto("Trabajo académico personal. No está afiliado ni respaldado por Palantir, "
              "la ONU ni la Unión Europea.", 26, color=(170, 178, 190), alto=34)
    pdf.set_font("DejaVu", "", 28)
    pdf.set_text_color(170, 178, 190)
    pdf.set_xy(ANCHO - MARGEN - 200, ALTO - 100)
    pdf.cell(200, 40, f"1/{TOTAL}", align="R")


def crear() -> Path:
    pdf = Carrusel()
    portada(pdf)

    pdf.pagina(2, "El problema", "La ley se detiene en lo militar")
    pdf.texto("El Reglamento europeo de IA no se aplica al uso exclusivamente militar (art. 2.3).", 50)
    pdf.ln(30)
    pdf.texto("Remite al Derecho internacional, que no tiene reglas sobre IA.", 50, bold=True, color=ACENTO)

    pdf.pagina(3, "El libro", "Todo empezó con un libro")
    pdf.texto("En The Technological Republic (2025), Alex Karp, CEO de Palantir, pide que las "
              "tecnológicas vuelvan a trabajar para la defensa de Occidente.", 44)
    pdf.ln(40)
    pdf.texto("¿Con qué reglas?", 64, bold=True, color=ACENTO)

    pdf.pagina(4, "La empresa", "Qué es Palantir")
    pdf.texto("Empresa estadounidense fundada en 2003.", 50)
    pdf.ln(36)
    for nombre, uso in (("Gotham", "inteligencia y policía"), ("Foundry", "empresas"),
                        ("AIP", "inteligencia artificial")):
        pdf.texto(f"{nombre}", 56, bold=True, color=ACENTO, alto=68)
        pdf.texto(uso, 46, color=SUAVE)
        pdf.ln(18)
    pdf.ln(12)
    pdf.texto("Clientes civiles, policiales y militares.", 50, bold=True)

    pdf.pagina(5, "El caso Palantir", "Una empresa, tres leyes")
    pdf.fila("ALTO RIESGO", AMBAR, "Policía de Hesse (Gotham)")
    pdf.fila("RIESGO MÍNIMO", VERDE, "Airbus (Foundry)")
    pdf.fila("FUERA", GRIS, "OTAN (Maven Smart System): fuera del Reglamento europeo de IA")
    pdf.ln(10)
    pdf.texto("El uso que más puede afectar a la vida es el único sin obligaciones.", 46, bold=True, color=ACENTO)

    pdf.add_page()
    pdf.set_fill_color(*PAPEL)
    pdf.rect(0, 0, ANCHO, ALTO, "F")
    pdf.set_fill_color(*ACENTO)
    pdf.rect(0, 0, ANCHO, 14, "F")
    pdf.set_y(MARGEN + 40)
    pdf.texto("LO QUE DESAPARECE", 30, bold=True, color=ACENTO)
    pdf.ln(60)
    pdf.texto("12 de 19", 170, bold=True, color=ACENTO, alto=200)
    pdf.ln(40)
    pdf.texto("obligaciones de un sistema de alto riesgo no existen en uso militar:", 56, bold=True, alto=70)
    pdf.ln(40)
    pdf.texto("registros, control de sesgos o avisar si falla.", 50, color=SUAVE)
    pdf.pie(6)

    pdf.pagina(7, "ONU y Unión Europea", "La ONU recomienda.\nLa UE, solo civil.")
    pdf.texto("La ONU afirma que el Derecho internacional se aplica a la IA militar, pero no puede obligar.", 50)
    pdf.ln(30)
    pdf.texto("La UE obliga, pero solo en lo civil.", 50, bold=True, color=ACENTO)

    pdf.pagina(8, "Otras regiones", "El resto del mundo pide más")
    pdf.fila("ÁFRICA", ACENTO, "CEDEAO (2024): tratado vinculante", size=44)
    pdf.fila("LATINOAMÉRICA", ACENTO, "Comunicado de Belén (2023): tratado vinculante", size=44)
    pdf.fila("ASIA", GRIS, "ASEAN (2025): salvaguardias voluntarias", size=44)
    pdf.ln(6)
    pdf.texto("Ginebra decide del 16 al 20 de noviembre.", 46, bold=True)

    pdf.pagina(9, "Responsabilidad", "Si la máquina falla, ¿quién responde?")
    pdf.fila("SÍ", VERDE, "El Estado")
    pdf.fila("SOLO CON INTENCIÓN", AMBAR, "El analista")
    pdf.fila("NO", ACENTO, "La empresa: la Corte Penal Internacional solo juzga a personas")
    pdf.texto("Escenario ficticio.", 34, color=SUAVE)

    pdf.pagina(10, "Mi defensa · ejercicio académico", "Mi defensa como jurista de Palantir")
    for punto in ("Aceptar el Derecho aplicable.", "Distinguir el apoyo a la decisión de las armas autónomas.",
                  "Ofrecer ya registros, control humano y pruebas de sesgos."):
        pdf.texto(f"→  {punto}", 48, alto=62)
        pdf.ln(24)

    pdf.pagina(11, "En resumen", "En resumen")
    for punto in ("La UE regula la IA civil, no la militar.", "La ONU trata la militar, pero solo recomienda.",
                  "Las empresas apenas tienen obligaciones.", "La mejor defensa: trazabilidad y control humano."):
        pdf.texto(f"•  {punto}", 48, alto=62, bold=punto.startswith("La mejor"))
        pdf.ln(20)

    pdf.add_page()
    pdf.set_fill_color(*TINTA)
    pdf.rect(0, 0, ANCHO, ALTO, "F")
    pdf.set_y(MARGEN)
    pdf.texto("TU TURNO", 28, bold=True, color=(224, 154, 143))
    pdf.set_y(380)
    pdf.texto("¿Qué le exigirías a una empresa que vende IA a un ejército?", 76, bold=True, color=BLANCO, alto=92)
    pdf.ln(60)
    pdf.texto("Te leo en los comentarios.", 50, color=(214, 220, 228))
    pdf.pie(12, color=(170, 178, 190), linea=(70, 80, 95))

    pdf.output(str(DESTINO))
    return DESTINO


if __name__ == "__main__":
    print(f"Creado: {crear()}")
