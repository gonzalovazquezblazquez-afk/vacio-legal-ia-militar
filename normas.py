"""Textos oficiales y verificación de citas.

Toda cita legal del proyecto (las que escribe el código y las que propone la IA) es un objeto `Cita`.
Antes de mostrarla, `verificar()` comprueba que el fragmento aparece palabra por palabra en el
artículo y apartado que se dicen, dentro del texto oficial descargado con legislacion/descargar_textos.py.
"""

import json
import re
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

CARPETA_LEGISLACION = Path(__file__).parent / "legislacion"
NORMAS = json.loads((CARPETA_LEGISLACION / "normas.json").read_text(encoding="utf-8"))

ClaveNorma = Literal["RIA", "PA1", "CCE", "OMN", "ER", "CP", "PC", "CNU", "CDI", "AG78", "AG79", "AG80", "CCW19"]
PREFIJOS = {"articulo": "art", "considerando": "cons", "anexo": "anexo"}
# La parte inicial de cada norma. En el Protocolo I del BOE incluye las declaraciones de España al ratificarlo
NOMBRE_PREAMBULO = {"PA1": "declaraciones de España en el instrumento de ratificación", "RIA": "parte expositiva"}


class Cita(BaseModel):
    norma: ClaveNorma = Field(description="RIA = Reglamento de IA; PA1 = Protocolo Adicional I; "
                                          "CCE = Convenio Marco del Consejo de Europa; OMN = Ómnibus digital sobre IA; "
                                          "ER = Estatuto de Roma; CP = Código Penal; PC = Posición Común 2008/944/PESC; "
                                          "CNU = Carta de la ONU; CDI = Artículos sobre responsabilidad del Estado; "
                                          "AG78, AG79, AG80 = resoluciones 78/241, 79/239 y 80/58 de la Asamblea "
                                          "General; CCW19 = principios rectores de 2019 sobre armas autónomas")
    tipo: Literal["articulo", "considerando", "anexo", "preambulo", "documento"]
    numero: str = Field(description="Número del artículo o considerando ('14', '24'), del anexo en romanos ('III'), "
                                    "o cadena vacía para el preámbulo")
    apartado: str = Field(description="Apartado o punto numerado ('5'), o cadena vacía si no tiene o se cita entero")
    letra: str = Field(description="Letra dentro del apartado ('h'), o cadena vacía")
    texto: str = Field(description="Fragmento LITERAL y continuo del texto oficial, sin puntos suspensivos")

    @property
    def unidad(self) -> str:
        if self.tipo in ("preambulo", "documento"):
            return "preambulo" if self.tipo == "preambulo" else "texto"
        return f"{PREFIJOS[self.tipo]}-{self.numero}"

    @property
    def referencia(self) -> str:
        """Por ejemplo: 'art. 5.1.h) del Reglamento de IA' o 'anexo III, punto 5, letra d)'."""
        letra = f"{self.letra})" if self.letra else ""
        if self.tipo == "articulo":
            partes = ".".join(p for p in (self.numero, self.apartado) if p)
            ref = f"art. {partes}" + (f".{letra}" if letra else "")
        elif self.tipo == "anexo":
            ref = f"anexo {self.numero}" + (f", punto {self.apartado}" if self.apartado else "")
            ref += f", letra {letra}" if letra else ""
        elif self.tipo == "documento":
            # Documentos de la ONU: se guardan enteros; el párrafo se muestra pero no se comprueba por separado
            ref = (f"párr. {self.apartado}" if self.apartado else "") + (f".{letra}" if letra else "")
            return f"{NORMAS[self.norma]['abreviatura']}" + (f", {ref}" if ref else "")
        elif self.tipo == "considerando":
            ref = f"considerando {self.numero}"
        else:
            ref = NOMBRE_PREAMBULO.get(self.norma, "preámbulo")
        abreviatura = NORMAS[self.norma]["abreviatura"]
        return f"{ref} {_preposicion(abreviatura)} {abreviatura}"


def _preposicion(abreviatura: str) -> str:
    """«del Reglamento», «de la Carta», «de los Artículos»."""
    if abreviatura.startswith(("Carta", "Posición", "Resolución")):
        return "de la"
    return "de los" if abreviatura.startswith("Artículos") else "del"


def cita(norma: str, referencia: str, texto: str) -> Cita:
    """Atajo para escribir citas en el código: cita("RIA", "art. 14.5", "...") o cita("RIA", "anexo III.5.d", ...)."""
    if referencia == "preambulo":
        return Cita(norma=norma, tipo="preambulo", numero="", apartado="", letra="", texto=texto)
    if referencia.startswith("párr. ") or referencia == "documento":
        partes = referencia.removeprefix("párr. ").split(".") if referencia != "documento" else ["", ""]
        return Cita(norma=norma, tipo="documento", numero="", apartado=partes[0],
                    letra=partes[1] if len(partes) > 1 else "", texto=texto)
    tipo, resto = referencia.split(" ", 1)
    partes = resto.split(".")
    tipo = {"art.": "articulo", "cons.": "considerando", "anexo": "anexo"}[tipo]
    return Cita(norma=norma, tipo=tipo, numero=partes[0],
                apartado=partes[1] if len(partes) > 1 else "", letra=partes[2] if len(partes) > 2 else "",
                texto=texto)


# --- Modificaciones del Ómnibus digital (Reglamento (UE) 2026/1744) --------------------------
# El BOE publica el Reglamento de IA tal como se aprobó en 2024. Estos son los apartados que el
# Ómnibus cambió (comprobado en su artículo 1), para avisar cuando una cita apunta a uno de ellos.
# "*" significa que afecta a todo el artículo (o que no se detalla qué apartado). Las simples
# inserciones de apartados nuevos no cambian el texto citado y no generan aviso.

MODIFICACIONES_OMNIBUS = {
    "art-2": {"2": "apartado sustituido", "7": "apartado sustituido", "13": "apartado añadido"},
    "art-3": {"14": "punto sustituido; además se añaden puntos nuevos"},
    "art-4": {"*": "artículo sustituido íntegramente (la alfabetización pasa a ser un deber de «apoyar la promoción»)"},
    "art-5": {"1": "se insertan las letras b bis) y b ter); la letra h) no cambia"},
    "art-10": {"1": "apartado sustituido", "5": "apartado suprimido", "6": "apartado sustituido"},
    "art-11": {"1": "se sustituye el párrafo segundo de este apartado; el primero no cambia"},
    "art-17": {"2": "apartado sustituido"},
    "art-25": {"2": "apartado sustituido", "4": "se sustituye el párrafo primero"},
    "art-27": {"4": "apartado sustituido", "5": "apartado sustituido"},
    "art-43": {"3": "apartado sustituido"},
    "art-50": {"7": "apartado sustituido"},
    "art-72": {"3": "apartado sustituido"},
    "art-99": {"1": "apartado sustituido", "4": "se inserta una letra nueva"},
    "art-111": {"*": "artículo modificado"},
    "art-113": {"*": "se sustituyen las letras a) y c) del párrafo tercero y se añade la letra d): "
                     "el alto riesgo del anexo III se aplica desde el 2 de diciembre de 2027"},
}
# Otros artículos que el Ómnibus modifica y que este proyecto no cita
for _numero in (28, 29, 30, 40, 42, 56, 57, 58, 60, 63, 64, 69, 70, 75, 76, 77, 95, 96, 97):
    MODIFICACIONES_OMNIBUS[f"art-{_numero}"] = {"*": "artículo modificado"}


# --- Verificación ------------------------------------------------------------------------------

def _normalizar(texto: str) -> str:
    # Ignora espacios, saltos de línea, tipo de comillas y mayúsculas
    for a, b in (("«", '"'), ("»", '"'), ("“", '"'), ("”", '"'), ("’", "'")):
        texto = texto.replace(a, b)
    return " ".join(texto.split()).casefold()


# «1.», «1)» o, en el Código Penal, «1.º»
_INICIO_APARTADO = re.compile(r"^(\d+)(?:\.º|[.)])\s")


@cache
def _textos_unidad(norma: str, unidad: str) -> tuple[str, dict[str, str]] | None:
    """Texto normalizado de un artículo (o considerando, o anexo) y de cada uno de sus apartados."""
    datos = NORMAS[norma]["unidades"].get(unidad)
    if datos is None:
        return None
    apartados: dict[str, list[str]] = {}
    actual = None
    for linea in datos["lineas"]:
        inicio = _INICIO_APARTADO.match(linea)
        if inicio:
            actual = inicio.group(1)
        if actual is not None:
            apartados.setdefault(actual, []).append(linea)
    return (_normalizar(" ".join(datos["lineas"])),
            {numero: _normalizar(" ".join(lineas)) for numero, lineas in apartados.items()})


@dataclass(frozen=True)
class Verificacion:
    estado: Literal["verificada", "otro_apartado", "no_encontrada", "sin_unidad"]
    aviso_omnibus: str = ""

    @property
    def ok(self) -> bool:
        return self.estado == "verificada"

    @property
    def mensaje(self) -> str:
        return {
            "verificada": "Cita comprobada palabra por palabra en el texto oficial",
            "otro_apartado": "El texto existe en ese artículo, pero no en el apartado indicado",
            "no_encontrada": "Este fragmento no aparece en el artículo indicado: no te fíes de la cita",
            "sin_unidad": "Ese artículo, considerando o anexo no existe en el texto oficial",
        }[self.estado]


@cache
def _verificar(norma: str, unidad: str, apartado: str, texto: str) -> Verificacion:
    textos = _textos_unidad(norma, unidad)
    if textos is None:
        return Verificacion("sin_unidad")
    completo, apartados = textos
    fragmento = _normalizar(texto).strip(' ."')
    if not fragmento or fragmento not in completo:
        return Verificacion("no_encontrada")
    if apartado and unidad != "texto" and fragmento not in apartados.get(apartado, ""):
        return Verificacion("otro_apartado")
    aviso = ""
    if norma == "RIA" and unidad in MODIFICACIONES_OMNIBUS:
        cambios = MODIFICACIONES_OMNIBUS[unidad]
        aviso = cambios.get(apartado) or cambios.get("*", "")
    return Verificacion("verificada", aviso)


def verificar(c: Cita) -> Verificacion:
    return _verificar(c.norma, c.unidad, c.apartado, c.texto)
