"""Descarga los textos oficiales que usa el proyecto y los guarda troceados por artículos.

Uso:
    .venv/bin/python legislacion/descargar_textos.py

Genera legislacion/normas.json con tres normas:
  - RIA: Reglamento (UE) 2024/1689 de Inteligencia Artificial (copia del DOUE publicada por el BOE).
  - PA1: Protocolo Adicional I a los Convenios de Ginebra, tal como lo publicó el BOE al ratificarlo
         España en 1989 (incluye las declaraciones interpretativas de España).
  - CCE: Convenio Marco del Consejo de Europa sobre Inteligencia Artificial (DOUE, copia del BOE).
  - ER:  Estatuto de Roma de la Corte Penal Internacional (texto consolidado del BOE).
  - CP:  Código Penal (texto consolidado del BOE; solo los artículos que usa el proyecto).
  - PC:  Posición Común 2008/944/PESC sobre exportación de tecnología y equipos militares (DOUE, copia del BOE).
  - CNU: Carta de las Naciones Unidas (texto consolidado del BOE).
  - CDI: Artículos sobre la responsabilidad del Estado (Comisión de Derecho Internacional, anexo de la
         resolución 56/83 de la Asamblea General).
  - AG78, AG79, AG80, CCW19: resoluciones de la Asamblea General y principios rectores de la Convención sobre
         Ciertas Armas Convencionales sobre IA militar y armas autónomas (documentos oficiales de la ONU en
         español, docs.un.org). Se guardan enteros, sin trocear, y las citas se comprueban sobre todo el texto.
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
import xml.etree.ElementTree as ET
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
    "ER": {
        "nombre": "Estatuto de Roma de la Corte Penal Internacional (1998)",
        "abreviatura": "Estatuto de Roma",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-2002-10139",
        "api": "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/BOE-A-2002-10139/texto",
        "publicacion": "BOE núm. 126, de 27 de mayo de 2002 (BOE-A-2002-10139), texto consolidado",
    },
    "CP": {
        "nombre": "Código Penal (Ley Orgánica 10/1995, de 23 de noviembre)",
        "abreviatura": "Código Penal",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444",
        "api": "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/BOE-A-1995-25444/texto",
        "publicacion": "BOE núm. 281, de 24 de noviembre de 1995 (BOE-A-1995-25444), texto consolidado",
        # Solo autoría y participación, personas jurídicas y delitos contra personas protegidas en conflicto armado
        "articulos": ["28", "29", "31 bis", "608", "609", "610", "611", "612", "613", "614", "614 bis", "615 bis"],
    },
    "CNU": {
        "nombre": "Carta de las Naciones Unidas (San Francisco, 26 de junio de 1945)",
        "abreviatura": "Carta de las Naciones Unidas",
        "url": "https://www.boe.es/buscar/act.php?id=BOE-A-1990-27553",
        "api": "https://www.boe.es/datosabiertos/api/legislacion-consolidada/id/BOE-A-1990-27553/texto",
        "publicacion": "BOE núm. 275, de 16 de noviembre de 1990 (BOE-A-1990-27553), texto consolidado",
        "solo_primer_tratado": True,  # el mismo documento incluye el Estatuto de la Corte Internacional de Justicia
    },
    "CDI": {
        "nombre": "Artículos sobre la responsabilidad del Estado por hechos internacionalmente ilícitos "
                  "(Comisión de Derecho Internacional)",
        "abreviatura": "Artículos sobre responsabilidad del Estado",
        "url": "https://docs.un.org/es/A/RES/56/83?direct=true",
        "publicacion": "Anexo de la resolución 56/83 de la Asamblea General de las Naciones Unidas, de 12 de "
                       "diciembre de 2001 (A/RES/56/83)",
    },
    "AG78": {
        "nombre": "Resolución 78/241 de la Asamblea General: Sistemas de armas autónomos letales",
        "abreviatura": "Resolución 78/241 de la Asamblea General de la ONU",
        "url": "https://docs.un.org/es/A/RES/78/241?direct=true",
        "publicacion": "A/RES/78/241, aprobada el 22 de diciembre de 2023",
        "formato": "documento",
    },
    "AG79": {
        "nombre": "Resolución 79/239 de la Asamblea General: La inteligencia artificial en el ámbito militar y sus "
                  "implicaciones para la paz y la seguridad internacionales",
        "abreviatura": "Resolución 79/239 de la Asamblea General de la ONU",
        "url": "https://docs.un.org/es/A/RES/79/239?direct=true",
        "publicacion": "A/RES/79/239, aprobada el 24 de diciembre de 2024",
        "formato": "documento",
    },
    "AG80": {
        "nombre": "Resolución 80/58 de la Asamblea General: La inteligencia artificial en el ámbito militar y sus "
                  "implicaciones para la paz y la seguridad internacionales",
        "abreviatura": "Resolución 80/58 de la Asamblea General de la ONU",
        "url": "https://docs.un.org/es/A/RES/80/58?direct=true",
        "publicacion": "A/RES/80/58, aprobada el 1 de diciembre de 2025",
        "formato": "documento",
    },
    "CCW19": {
        "nombre": "Principios rectores sobre las tecnologías emergentes en el ámbito de los sistemas de armas "
                  "autónomos letales (Convención sobre Ciertas Armas Convencionales)",
        "abreviatura": "Principios rectores de la Convención sobre Ciertas Armas Convencionales",
        "url": "https://docs.un.org/es/CCW/MSP/2019/9?direct=true",
        "publicacion": "Anexo III del informe final de la Reunión de las Altas Partes Contratantes de 2019 "
                       "(CCW/MSP/2019/9)",
        "formato": "documento",
    },
    "PC": {
        "nombre": "Posición Común 2008/944/PESC del Consejo, que define las normas comunes que rigen el control de "
                  "las exportaciones de tecnología y equipos militares",
        "abreviatura": "Posición Común 2008/944/PESC",
        "url": "https://www.boe.es/doue/2008/335/L00099-00103.pdf",
        "publicacion": "DOUE L 335, de 13 de diciembre de 2008 (copia en PDF publicada por el BOE). Texto original: "
                       "la Decisión (PESC) 2019/1560 lo modificó sin cambiar el criterio 2",
    },
}


def descargar(url: str) -> bytes:
    # La API de datos abiertos del BOE solo responde si se pide XML expresamente
    peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/xml"})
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


def trocear_xml_consolidado(xml: bytes, articulos: list[str] | None = None, solo_primer_tratado: bool = False) -> dict:
    """Texto consolidado del BOE (API de datos abiertos): la versión vigente de cada artículo."""
    unidades: dict = {}
    for bloque in ET.fromstring(xml).findall("./data/texto/bloque"):
        articulo = re.match(r"Artículo (\d+(?: bis| ter| quater| quáter)?)\b", bloque.get("titulo") or "")
        if not articulo or (articulos and articulo.group(1) not in articulos):
            continue
        if solo_primer_tratado and f"art-{articulo.group(1)}" in unidades:
            break  # empieza otro texto anejo (en la Carta, el Estatuto de la Corte Internacional de Justicia)
        version_vigente = bloque.findall("version")[-1]
        lineas = [_limpiar("".join(p.itertext())) for p in version_vigente.iter("p")
                  if p.get("class") not in ("nota_pie", "nota_pie_2")]
        lineas = [linea for linea in lineas if linea]
        titulo = lineas.pop(0) if lineas and lineas[0].startswith("Artículo") else f"Artículo {articulo.group(1)}"
        unidades[f"art-{articulo.group(1)}"] = {"titulo": titulo, "lineas": lineas}
    return unidades


# Encabezados y pies de página que el PDF del DOUE intercala en el texto
_RUIDO_PDF = re.compile(
    r"^(ES DO L de .*|DO L de .*|\d+/\d+ ELI: .*|ELI: .*|Diario Oficial|de la Unión Europea|ES|Serie L|"
    r"\d{4}/\d+ \d+\.\d+\.\d{4}|TRADUCCIÓN|.*Diario Oficial de la Unión Europea( \d+\.\d+\.\d{4})?)$"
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
        elif actual[-1].endswith("\xad"):  # guion de corte de palabra al final de la línea
            actual[-1] = actual[-1][:-1] + lineas[i]
        else:
            actual[-1] += " " + lineas[i]
        i += 1
    return unidades


if __name__ == "__main__":
    normas = {}
    for clave, datos in FUENTES.items():
        print(f"Descargando {datos['abreviatura']}…")
        contenido = descargar(datos.get("api", datos["url"]))
        if "api" in datos:
            unidades = trocear_xml_consolidado(contenido, datos.get("articulos"), datos.get("solo_primer_tratado", False))
        elif datos.get("formato") == "documento":
            texto = " ".join(_limpiar(p.extract_text() or "") for p in PdfReader(io.BytesIO(contenido)).pages)
            unidades = {"texto": {"titulo": datos["abreviatura"], "lineas": [texto]}}
        elif contenido.startswith(b"%PDF"):
            unidades = trocear_pdf_doue(contenido)
        else:
            unidades = trocear_html_boe(contenido, solo_primer_tratado=(clave == "PA1"))
        datos = {k: v for k, v in datos.items() if k not in ("api", "articulos", "solo_primer_tratado", "formato")}
        normas[clave] = {**datos, "descargado": f"{date.today():%d/%m/%Y}", "unidades": unidades}
        print(f"  {len(unidades)} unidades ({sum(k.startswith('art-') for k in unidades)} artículos)")
    DESTINO.write_text(json.dumps(normas, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Creado {DESTINO}")
