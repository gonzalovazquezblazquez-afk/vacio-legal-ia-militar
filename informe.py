"""Genera el «informe del vacío» en PDF.

    .venv/bin/python informe.py      (crea los PDF de los casos de ejemplo en ejemplos/)
"""

from datetime import date
from pathlib import Path

from fpdf import FPDF
from fpdf.fonts import FontFace

from empresas import ACTORES_POR_ID, PELIGROS_POR_ID, RESPUESTAS
from informe_ia import InformeVacio, comprobar
from normas import NORMAS, verificar
from obligaciones import ESTADOS_MILITAR, OBLIGACIONES_POR_ID
from regimen import CATEGORIAS, Resultado

CARPETA_FUENTES = Path(__file__).parent / "fuentes"
TINTA = (30, 30, 30)
GRIS = (110, 110, 110)
VERDE = (39, 140, 80)
ROJO = (192, 57, 43)
AMBAR = (214, 158, 0)
AZUL = (39, 90, 160)
COLOR_CATEGORIA = {
    "fuera": (90, 90, 90), "prohibido": ROJO, "excepcion_autorizada": ROJO,
    "alto_riesgo": AMBAR, "posible_excepcion_6_3": AMBAR, "minimo": VERDE,
}
COLOR_GRAVEDAD = {"alta": ROJO, "media": AMBAR, "baja": AZUL}
COLOR_MILITAR = {"no": ROJO, "indirecto": AMBAR, "parcial": AMBAR}
PRINCIPIOS = {"distincion": "Distinción", "proporcionalidad": "Proporcionalidad", "precauciones": "Precauciones",
              "responsabilidad": "Responsabilidad", "otro": "Otro"}
AVISO = ("Apoyo para el análisis jurídico, no un dictamen. El análisis lo ha preparado una inteligencia artificial y "
         "puede contener errores; la clasificación la calcula el código y cada cita se comprueba contra el texto "
         "oficial, pero una persona debe revisar el informe. Solo se analizan sistemas ficticios.")


class _Informe(FPDF):
    def footer(self):
        self.set_y(-14)
        self.set_font("DejaVu", size=7)
        self.set_text_color(*GRIS)
        self.cell(0, 4, "Informe del vacío legal de la IA militar · Apoyo al análisis jurídico, no es un dictamen",
                  align="L")
        self.set_x(self.l_margin)
        self.cell(0, 4, f"Página {self.page_no()} de {{nb}}", align="R")

    def parrafo(self, texto, *, size=10, bold=False, color=TINTA, sangria=0.0, alto=5.0):
        self.set_font("DejaVu", "B" if bold else "", size)
        self.set_text_color(*color)
        self.set_x(self.l_margin + sangria)
        self.multi_cell(self.epw - sangria, alto, texto, align="L", new_x="LMARGIN", new_y="NEXT")

    def seccion(self, texto):
        if self.will_page_break(30):
            self.add_page()
        self.ln(4)
        self.parrafo(texto, size=13, bold=True, alto=8)
        self.ln(1)

    def etiqueta(self, texto, color, ancho=24):
        self.set_fill_color(*color)
        self.set_text_color(255, 255, 255)
        self.set_font("DejaVu", "B", 7)
        self.cell(ancho, 5.5, texto, fill=True, align="C")
        self.set_x(self.get_x() + 2)

    def caja_regimen(self, titulo: str, resultado: Resultado, x: float, y: float, ancho: float):
        self.set_xy(x, y)
        self.set_font("DejaVu", "", 8)
        self.set_text_color(*GRIS)
        self.cell(ancho, 5, titulo, new_x="LEFT", new_y="NEXT")
        self.set_fill_color(*COLOR_CATEGORIA[resultado.categoria])
        self.set_text_color(255, 255, 255)
        self.set_font("DejaVu", "B", 11)
        self.cell(ancho, 10, resultado.titular, fill=True, align="C", new_x="LEFT", new_y="NEXT")


def generar_informe(informe: InformeVacio, titulo: str, validacion: dict | None = None,
                    es_ejemplo: bool = False) -> bytes:
    """validacion: {"nombre": ..., "fecha": ...} si una persona ha revisado el informe; None si es un borrador."""
    comprobacion = comprobar(informe)
    pdf = _Informe(format="A4")
    pdf.set_margins(18, 18, 18)
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_font("DejaVu", "", CARPETA_FUENTES / "DejaVuSans.ttf")
    pdf.add_font("DejaVu", "B", CARPETA_FUENTES / "DejaVuSans-Bold.ttf")
    pdf.set_title("Informe del vacío legal de la IA militar")
    pdf.add_page()

    # --- Portada ------------------------------------------------------------------------------
    pdf.parrafo("Informe del vacío legal", size=19, bold=True, alto=9)
    pdf.parrafo("Mismo sistema, distintos usos, distintas leyes", size=11, color=GRIS, alto=6)
    pdf.ln(1)
    origen = "Informe de ejemplo preparado de antemano (modo demo)" if es_ejemplo else "Informe generado con la API de Claude"
    pdf.parrafo(f"Sistema ficticio: {titulo} · {origen} · {date.today():%d/%m/%Y}", size=9, color=GRIS)
    pdf.ln(3)
    if validacion:
        pdf.set_fill_color(225, 243, 231)
        estado = f"Validado por {validacion['nombre']} el {validacion['fecha']}."
    else:
        pdf.set_fill_color(253, 236, 214)
        estado = "BORRADOR: pendiente de validación humana. Nadie ha revisado todavía este informe."
    pdf.set_font("DejaVu", "B", 9)
    pdf.set_text_color(*TINTA)
    pdf.multi_cell(0, 5, estado, fill=True, padding=3, align="L", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    pdf.set_fill_color(253, 246, 214)
    pdf.set_font("DejaVu", size=8)
    pdf.multi_cell(0, 4.5, AVISO, fill=True, padding=3, align="L", new_x="LMARGIN", new_y="NEXT")

    pdf.seccion("El sistema")
    pdf.parrafo(informe.resumen_sistema, size=10)

    # --- Régimen jurídico, calculado por el código --------------------------------------------
    pdf.seccion("Qué ley se aplica")
    ancho = (pdf.epw - 6) / 2
    y_inicio = pdf.get_y()
    pdf.caja_regimen("Uso descrito", comprobacion.regimen_uso, pdf.l_margin, y_inicio, ancho)
    pdf.caja_regimen("Uso civil o policial equivalente", comprobacion.regimen_civil, pdf.l_margin + ancho + 6,
                     y_inicio, ancho)
    pdf.set_xy(pdf.l_margin, y_inicio + 18)
    pdf.parrafo(f"Uso civil o policial equivalente: {informe.uso_civil_equivalente}.", size=8, color=GRIS, alto=4)
    pdf.ln(1)
    coincide = ("La IA llega a la misma clasificación." if comprobacion.clasificacion_coincide else
                f"Atención: la IA proponía «{CATEGORIAS[informe.clasificacion_civil]}». Prevalece el cálculo del "
                "código, pero conviene revisarlo.")
    pdf.parrafo(f"Clasificación calculada por el código con el árbol de decisión del Reglamento de IA. {coincide}",
                size=8, color=GRIS, alto=4)
    pdf.ln(2)
    for paso in comprobacion.regimen_uso.pasos:
        if pdf.will_page_break(15):
            pdf.add_page()
        pdf.parrafo(f"{paso.pregunta} {paso.respuesta}.", size=9, bold=True, alto=4.5)
        pdf.parrafo(f"{paso.explicacion} ({'; '.join(c.referencia for c in paso.citas)})", size=8, color=GRIS,
                    sangria=3, alto=4)
        pdf.ln(1)
    pdf.parrafo(informe.explicacion_clasificacion, size=9)

    # --- Lo que desaparece ---------------------------------------------------------------------
    pdf.seccion("Lo que desaparece en uso militar")
    pdf.set_font("DejaVu", size=8)
    pdf.set_text_color(*TINTA)
    pdf.set_draw_color(220, 220, 220)
    pdf.set_fill_color(255, 255, 255)
    with pdf.table(col_widths=(40, 26, 26, 82), line_height=4.2, padding=1.2,
                   borders_layout="HORIZONTAL_LINES", text_align="LEFT",
                   headings_style=FontFace(emphasis="BOLD", fill_color=(236, 240, 245))) as tabla:
        cabecera = tabla.row()
        for t in ("Obligación", "Artículo", "En uso militar", "Qué supone para este sistema"):
            cabecera.cell(t)
        for perdida in informe.obligaciones_perdidas:
            o = OBLIGACIONES_POR_ID[perdida.obligacion]
            fila = tabla.row()
            fila.cell(o.nombre)
            fila.cell(o.articulo_corto)
            fila.cell(ESTADOS_MILITAR[o.militar])
            fila.cell(perdida.consecuencia)

    # --- Riesgos y propuesta -------------------------------------------------------------------
    pdf.seccion("Riesgos que quedan sin cubrir")
    for r in informe.riesgos_sin_cubrir:
        if pdf.will_page_break(20):
            pdf.add_page()
        pdf.etiqueta(r.gravedad.upper(), COLOR_GRAVEDAD[r.gravedad], ancho=16)
        pdf.set_font("DejaVu", "B", 8)
        pdf.set_text_color(*GRIS)
        pdf.cell(0, 5.5, f"Principio afectado: {PRINCIPIOS[r.principio_afectado]}", new_x="LMARGIN", new_y="NEXT")
        pdf.parrafo(r.riesgo, size=9, bold=True, sangria=3)
        pdf.parrafo(r.explicacion, size=9, sangria=3)
        pdf.ln(1.5)

    pdf.seccion("Requisitos que podrían adoptarse voluntariamente")
    pdf.parrafo("Inspirados en las obligaciones que el Reglamento de IA impone en uso civil. Son requisitos de control "
                "jurídico, no de eficacia militar.", size=8, color=GRIS)
    pdf.ln(1)
    for i, req in enumerate(informe.requisitos_voluntarios, 1):
        if pdf.will_page_break(18):
            pdf.add_page()
        pdf.parrafo(f"{i}. {req.requisito}", size=9, bold=True)
        pdf.parrafo(f"Inspirado en: {OBLIGACIONES_POR_ID[req.inspirado_en].nombre} "
                    f"({OBLIGACIONES_POR_ID[req.inspirado_en].cita.referencia}). Vía: {req.como_adoptarlo}.",
                    size=8, color=GRIS, sangria=4, alto=4)
        pdf.ln(1.5)

    # --- Empresas, Estados y riesgos -------------------------------------------------------------
    if informe.responsabilidad_si_falla:
        pdf.seccion("Quién respondería si el sistema causara daños a civiles")
        pdf.set_font("DejaVu", size=8)
        pdf.set_text_color(*TINTA)
        pdf.set_fill_color(255, 255, 255)
        with pdf.table(col_widths=(42, 34, 98), line_height=4.2, padding=1.2,
                       borders_layout="HORIZONTAL_LINES", text_align="LEFT",
                       headings_style=FontFace(emphasis="BOLD", fill_color=(236, 240, 245))) as tabla:
            cabecera = tabla.row()
            for t in ("Quién", "En uso militar", "En este caso"):
                cabecera.cell(t)
            for r in informe.responsabilidad_si_falla:
                actor = ACTORES_POR_ID[r.actor]
                fila = tabla.row()
                fila.cell(actor.nombre)
                fila.cell(RESPUESTAS[actor.militar])
                fila.cell(r.consecuencia)

    for titulo, puntos in (("Cómo respondería la empresa", informe.respuesta_empresa),
                           ("Cómo responderían los Estados", informe.respuesta_estados)):
        if puntos:
            pdf.seccion(titulo)
            for punto in puntos:
                pdf.parrafo(f"• {punto}", size=9, sangria=2)
                pdf.ln(0.5)

    if informe.peligros_internacionales:
        pdf.seccion("Peligros para la comunidad internacional")
        for d in informe.peligros_internacionales:
            if pdf.will_page_break(18):
                pdf.add_page()
            peligro = PELIGROS_POR_ID[d.peligro]
            pdf.etiqueta(peligro.gravedad.upper(), COLOR_GRAVEDAD[peligro.gravedad], ancho=16)
            pdf.set_font("DejaVu", "B", 9)
            pdf.set_text_color(*TINTA)
            pdf.cell(0, 5.5, peligro.nombre, new_x="LMARGIN", new_y="NEXT")
            pdf.parrafo(d.como_se_manifiesta, size=9, sangria=3)
            pdf.ln(1.5)

    # --- Citas verificadas ---------------------------------------------------------------------
    pdf.seccion("Fundamentos")
    pdf.parrafo(f"{comprobacion.citas_verificadas} de {comprobacion.citas_total} citas comprobadas palabra por "
                "palabra en el artículo y apartado indicados del texto oficial.", size=8, color=GRIS)
    pdf.ln(1)
    for c in informe.citas:
        if pdf.will_page_break(22):
            pdf.add_page()
        v = verificar(c.cita)
        pdf.parrafo(c.cita.referencia, size=9, bold=True, alto=4.5)
        pdf.parrafo(f"«{c.cita.texto}»", size=8, color=GRIS, sangria=3, alto=4)
        pdf.parrafo(("✓ " if v.ok else "✗ ") + v.mensaje, size=7, bold=True, color=VERDE if v.ok else ROJO,
                    sangria=3, alto=4)
        if v.aviso_omnibus:
            pdf.parrafo(f"Nota: modificado por el Reglamento (UE) 2026/1744: {v.aviso_omnibus}.", size=7,
                        color=AMBAR, sangria=3, alto=4)
        pdf.parrafo(c.para_que, size=8, sangria=3, alto=4)
        pdf.ln(1.5)

    if informe.dudas_para_revision:
        pdf.seccion("Puntos para la revisión humana")
        for duda in informe.dudas_para_revision:
            pdf.parrafo(f"• {duda}", size=9, sangria=2)
            pdf.ln(0.5)

    pdf.seccion("Fuentes oficiales")
    for norma in NORMAS.values():
        if pdf.will_page_break(14):
            pdf.add_page()
        pdf.parrafo(norma["nombre"], size=8, bold=True, alto=4)
        pdf.parrafo(f"{norma['publicacion']}. {norma['url']} (descargado el {norma['descargado']})", size=7,
                    color=GRIS, alto=3.8)
        pdf.ln(1)
    return bytes(pdf.output())


if __name__ == "__main__":
    from casos import CASOS_POR_ID
    from informe_ia import cargar_ejemplos

    carpeta = Path(__file__).parent / "ejemplos"
    carpeta.mkdir(exist_ok=True)
    for clave, informe in cargar_ejemplos().items():
        destino = carpeta / f"informe_{clave}.pdf"
        destino.write_bytes(generar_informe(informe, CASOS_POR_ID[clave].titulo, es_ejemplo=True))
        print(f"Creado: {destino}")
