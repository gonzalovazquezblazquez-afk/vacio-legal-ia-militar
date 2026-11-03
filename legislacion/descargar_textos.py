"""Descarga los textos oficiales que usa el proyecto y los guarda troceados por artículos.

Uso:
    .venv/bin/python legislacion/descargar_textos.py

Genera legislacion/normas.json con tres normas:
  - RIA: Reglamento (UE) 2024/1689 de Inteligencia Artificial (copia del DOUE publicada por el BOE).
  - PA1: Protocolo Adicional I a los Convenios de Ginebra, tal como lo publicó el BOE al ratificarlo
         España en 1989 (incluye las declaraciones interpretativas de España).
  - CCE: Convenio Marco del Consejo de Europa sobre Inteligencia Artificial (DOUE, copia del BOE).
  - OMN: Reglamento (UE) 2026/1744 («Ómnibus digital sobre IA»), que modificó el Reglamento de IA en
         julio de 2026 (no toca la exclusión militar del art. 2.3, pero retrasa el calendario del alto
         riesgo y cambia algunos apartados). El BOE publica el Reglamento de IA tal como salió en 2024,
         sin consolidar, así que el verificador avisa cuando se cita un apartado modificado.

Cada norma queda dividida en «unidades» (artículos, considerandos, anexos) para que el verificador
de citas compruebe que un fragmento aparece en el artículo que se dice, no en cualquier parte.
"""

import io
import json
import re
import ssl
import urllib.request
from datetime import date
from pathlib import Path

import certifi
from bs4 import BeautifulSoup
from pypdf import PdfReader

DESTINO = Path(__file__).parent / "normas.json"

FUENTES = {
    "RIA": {
        "nombre": "Reglamento (UE) 2024/1689 de Inteligencia Artificial",
        "abreviatura": "Reglamento de IA",
        "url": "https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079",
        "publicacion": "DOUE L, 12 de julio de 2024 (copia publicada por el BOE: DOUE-L-2024-81079)",
    },
    "PA1": {
        "nombre": "Protocolo Adicional I a los Convenios de Ginebra de 1949 (1977)",
        "abreviatura": "Protocolo Adicional I",
        "url": "https://www.boe.es/buscar/doc.php?id=BOE-A-1989-17696",
        "publicacion": "BOE núm. 177, de 26 de julio de 1989 (BOE-A-1989-17696), instrumento de ratificación de España",
    },
    "CCE": {
        "nombre": "Convenio Marco del Consejo de Europa sobre Inteligencia Artificial y Derechos Humanos, "
                  "Democracia y Estado de Derecho",
        "abreviatura": "Convenio Marco del Consejo de Europa",
        "url": "https://www.boe.es/doue/2026/1081/L00001-00013.pdf",
        "publicacion": "DOUE L 2026/1081, de 13 de mayo de 2026 (copia en PDF publicada por el BOE)",
    },
    "OMN": {
        "nombre": "Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA), que modifica el Reglamento (UE) 2024/1689",
        "abreviatura": "Ómnibus digital sobre IA",
        "url": "https://www.boe.es/doue/2026/1744/L00001-00041.pdf",
        "publicacion": "DOUE L 2026/1744, de 24 de julio de 2026 (copia en PDF publicada por el BOE)",
    },
}


def descargar(url: str) -> bytes:
    peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    # certifi aporta los certificados raíz: el Python de macOS no siempre los trae instalados
    contexto = ssl.create_default_context(cafile=certifi.where())
    with urllib.request.urlopen(peticion, timeout=90, context=contexto) as respuesta:
        return respuesta.read()


def _limpiar(texto: str) -> str:
    return " ".join(texto.split())


def _unidad(unidades: dict, clave: str, titulo: str) -> list[str]:
    unidades[clave] = {"titulo": titulo, "lineas": []}
    return unidades[clave]["lineas"]


def trocear_html_boe(html: bytes, *, solo_primer_tratado: bool = False) -> dict:
    """Divide un documento HTML del BOE en considerandos, artículos y anexos.

    Las listas del BOE (letras a), b)... y los considerandos) son tablas de dos columnas:
    la primera lleva la letra o el número y la segunda el texto, y aquí se unen en una línea.
    """
    texto = BeautifulSoup(html, "html.parser").find(id="textoxslt")
    unidades: dict = {}
    actual = _unidad(unidades, "preambulo", "Parte expositiva")
    prefijo = ""
    vistos_articulos: set[str] = set()
    for elemento in texto.find_all(["h5", "p"]):
        clase = " ".join(elemento.get("class") or [])
        contenido = _limpiar(elemento.get_text(""))
        if not contenido:
            continue
        if elemento.name == "h5" and "articulo" in clase:
            numero = re.match(r"Artículo (\d+)", contenido).group(1)
            if solo_primer_tratado and numero in vistos_articulos:
                break  # el documento sigue con otro tratado (el Protocolo II) que no usamos
            vistos_articulos.add(numero)
            actual = _unidad(unidades, f"art-{numero}", contenido)
            continue
        if elemento.name == "h5" and "anexo_num" in clase:
            actual = _unidad(unidades, "anexo-" + contenido.split()[-1], contenido)
            continue
        if elemento.name == "h5":
            continue
        celda = elemento.find_parent("td")
        if celda is not None and celda.find_next_sibling("td") is not None:
            # Primera columna de una tabla: «a)», «1)», «(24)»...
            considerando = re.fullmatch(r"\((\d+)\)", contenido)
            if considerando and not vistos_articulos:
                actual = _unidad(unidades, f"cons-{considerando.group(1)}", f"Considerando ({considerando.group(1)})")
            else:
                prefijo = contenido + " "
            continue
        actual.append(prefijo + contenido)
        prefijo = ""
    return unidades


# Encabezados y pies de página que el PDF del DOUE intercala en el texto
_RUIDO_PDF = re.compile(
    r"^(ES DO L de .*|DO L de .*|\d+/\d+ ELI: .*|ELI: .*|Diario Oficial|de la Unión Europea|ES|Serie L|"
    r"\d{4}/\d+ \d+\.\d+\.\d{4}|TRADUCCIÓN)$"
)


def trocear_pdf_doue(pdf: bytes) -> dict:
    lineas = []
    for pagina in PdfReader(io.BytesIO(pdf)).pages:
        for linea in (pagina.extract_text() or "").splitlines():
            linea = linea.strip()
            if linea and not _RUIDO_PDF.match(linea):
                lineas.append(linea)
    unidades: dict = {}
    actual = _unidad(unidades, "preambulo", "Preámbulo")
    i = 0
    while i < len(lineas):
        articulo = re.fullmatch(r"Artículo (\d+)", lineas[i])
        if articulo:
            # La línea siguiente es el título del artículo
            actual = _unidad(unidades, f"art-{articulo.group(1)}", f"Artículo {articulo.group(1)}. {lineas[i + 1]}")
            i += 2
            continue
        if re.fullmatch(r"CAPÍTULO [IVX]+", lineas[i]):
            i += 2  # número y título del capítulo
            continue
        # El PDF corta las líneas por el ancho de la página: se vuelven a unir los párrafos
        nuevo_parrafo = re.match(r"^(\d+\.|[a-z] [A-ZÁÉÍÓÚ]|[a-z] [a-z])", lineas[i]) or not actual
        if nuevo_parrafo:
            actual.append(lineas[i])
        else:
            actual[-1] += " " + lineas[i]
        i += 1
    return unidades


if __name__ == "__main__":
    normas = {}
    for clave, datos in FUENTES.items():
        print(f"Descargando {datos['abreviatura']}…")
        contenido = descargar(datos["url"])
        if datos["url"].endswith(".pdf"):
            unidades = trocear_pdf_doue(contenido)
        else:
            unidades = trocear_html_boe(contenido, solo_primer_tratado=(clave == "PA1"))
        normas[clave] = {**datos, "descargado": f"{date.today():%d/%m/%Y}", "unidades": unidades}
        print(f"  {len(unidades)} unidades ({sum(k.startswith('art-') for k in unidades)} artículos)")
    DESTINO.write_text(json.dumps(normas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Creado {DESTINO}")
