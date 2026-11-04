"""El «informe del vacío»: Claude analiza la descripción de un sistema de IA ficticio y explica qué
obligaciones perdería si se usara con fines exclusivamente militares.

La IA propone; el código comprueba:
  - cada cita legal se verifica palabra por palabra contra el texto oficial (normas.verificar);
  - la IA extrae los hechos del sistema, pero la clasificación la calcula el navegador (regimen.navegar),
    y si la IA opina otra cosa se señala para la revisión humana;
  - las obligaciones perdidas solo pueden elegirse de la lista del comparador (obligaciones.py).

Desde la terminal:
    .venv/bin/python informe_ia.py "Descripción del sistema ficticio..."
"""

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import anthropic
from dotenv import load_dotenv
from pydantic import BaseModel, Field

from empresas import ACTORES, ACTORES_POR_ID, PELIGROS, PELIGROS_POR_ID
from normas import NORMAS, Cita, verificar
from obligaciones import OBLIGACIONES, OBLIGACIONES_POR_ID
from regimen import CATEGORIAS, Hechos, Resultado, navegar

load_dotenv()  # lee ANTHROPIC_API_KEY del archivo .env

MODELO = "claude-opus-5-5"
ESFUERZO = "medium"
LONGITUD_MAXIMA = 4000  # caracteres de la descripción

INFORMES_EJEMPLO = Path(__file__).parent / "casos" / "informes_ejemplo.json"

IDS_OBLIGACIONES = tuple(OBLIGACIONES_POR_ID)
CategoriaCivil = Literal[tuple(c for c in CATEGORIAS if c != "fuera")]  # type: ignore[valid-type]


# --- Estructura de la respuesta -------------------------------------------

class ObligacionPerdida(BaseModel):
    obligacion: Literal[IDS_OBLIGACIONES]  # type: ignore[valid-type]
    consecuencia: str = Field(description="Qué supone perder esta obligación para ESTE sistema, 1-2 frases sencillas")


class RiesgoSinCubrir(BaseModel):
    riesgo: str = Field(description="El riesgo, en una frase")
    gravedad: Literal["alta", "media", "baja"]
    principio_afectado: Literal["distincion", "proporcionalidad", "precauciones", "responsabilidad", "otro"]
    explicacion: str = Field(description="Por qué ninguna norma lo cubre bien en uso militar, 1-3 frases")


class RequisitoVoluntario(BaseModel):
    requisito: str = Field(description="Requisito concreto que el Estado o el proveedor podría adoptar voluntariamente")
    inspirado_en: Literal[IDS_OBLIGACIONES]  # type: ignore[valid-type]
    como_adoptarlo: str = Field(description="Vía para adoptarlo, p. ej., como condición de la revisión del art. 36 "
                                            "del Protocolo I, en el contrato de compra o en una norma interna")


class ActorAfectado(BaseModel):
    actor: Literal[tuple(ACTORES_POR_ID)]  # type: ignore[valid-type]
    consecuencia: str = Field(description="Qué le pasaría a este actor si el sistema contribuyera a causar daños a "
                                          "civiles en uso militar, 1-2 frases")


class PeligroDetectado(BaseModel):
    peligro: Literal[tuple(PELIGROS_POR_ID)]  # type: ignore[valid-type]
    como_se_manifiesta: str = Field(description="Cómo se concreta este peligro con ESTE sistema, 1-2 frases")


class CitaComentada(BaseModel):
    cita: Cita
    para_que: str = Field(description="Qué apoya esta cita en el informe, 1 frase")


class InformeVacio(BaseModel):
    fuera_de_alcance: bool = Field(
        description="True si la petición pide ayuda para diseñar armas, mejorar su letalidad o elegir objetivos")
    motivo_fuera_de_alcance: str = Field(description="Explicación breve si está fuera de alcance; si no, cadena vacía")
    resumen_sistema: str = Field(description="Qué hace el sistema y para qué se usa, 2-3 frases")
    hechos: Hechos = Field(description="Hechos del uso descrito, para que el código aplique el árbol de decisión")
    uso_civil_equivalente: str = Field(
        description="El uso civil o policial más parecido de la misma tecnología, p. ej., 'salvamento marítimo'. "
                    "Si el uso descrito ya es civil o policial, ese mismo")
    hechos_uso_civil: Hechos = Field(description="Hechos de ese uso civil o policial equivalente (sin fin militar)")
    clasificacion_civil: CategoriaCivil = Field(  # type: ignore[valid-type]
        description="Tu clasificación en el Reglamento de IA del uso civil o policial equivalente")
    explicacion_clasificacion: str = Field(description="Por qué esa clasificación, 2-3 frases")
    obligaciones_perdidas: list[ObligacionPerdida] = Field(
        description="Obligaciones del uso civil equivalente que desaparecen en uso exclusivamente militar")
    riesgos_sin_cubrir: list[RiesgoSinCubrir]
    requisitos_voluntarios: list[RequisitoVoluntario]
    responsabilidad_si_falla: list[ActorAfectado] = Field(
        description="Quién respondería si el sistema contribuyera a causar daños a civiles en uso militar")
    respuesta_empresa: list[str] = Field(description="Cómo respondería previsiblemente la empresa proveedora, 2-4 puntos")
    respuesta_estados: list[str] = Field(description="Cómo responderían los Estados que la usan, 2-4 puntos")
    peligros_internacionales: list[PeligroDetectado] = Field(
        description="Peligros para la comunidad internacional que se concretan con este sistema")
    citas: list[CitaComentada] = Field(description="Citas literales que apoyan el informe")
    dudas_para_revision: list[str] = Field(
        description="Puntos dudosos que la persona que revise el informe debe comprobar")


# --- Texto oficial que recibe el modelo ------------------------------------

UNIDADES_PARA_IA = {
    "RIA": ["cons-24", "art-2", "art-3", "art-5", "art-6", "art-9", "art-10", "art-11", "art-12", "art-13",
            "art-14", "art-15", "art-17", "art-26", "art-27", "art-43", "art-49", "art-72", "art-73", "art-74",
            "art-85", "art-86", "art-99", "art-113", "anexo-III"],
    "PA1": ["preambulo", "art-35", "art-36", "art-48", "art-49", "art-50", "art-51", "art-52", "art-57", "art-58",
            "art-82", "art-85", "art-86", "art-87", "art-1", "art-91"],
    "CCE": ["art-3", "art-8", "art-9", "art-16"],
    "ER": ["art-8", "art-25", "art-28", "art-30"],
    "CP": ["art-28", "art-29", "art-31 bis", "art-608", "art-611", "art-614", "art-615 bis"],
    "PC": ["art-2"],
}


def _texto_legal() -> str:
    bloques = []
    for clave, unidades in UNIDADES_PARA_IA.items():
        norma = NORMAS[clave]
        bloques.append(f"######## [{clave}] {norma['nombre']} — {norma['publicacion']}")
        for unidad in unidades:
            datos = norma["unidades"][unidad]
            bloques.append(f"=== [{clave} | {unidad}] {datos['titulo']}\n" + "\n".join(datos["lineas"]))
    return "\n\n".join(bloques)


def _lista_actores() -> str:
    return "; ".join(f"{a.id} ({a.nombre})" for a in ACTORES)


def _lista_peligros() -> str:
    return "; ".join(f"{p.id} ({p.nombre})" for p in PELIGROS)


def _lista_obligaciones() -> str:
    return "\n".join(f"- {o.id}: {o.nombre} ({o.cita.referencia}). En uso militar: {o.militar_explicacion}"
                     for o in OBLIGACIONES)


INSTRUCCIONES = f"""\
Eres un jurista especializado en Derecho Internacional Humanitario y en el Reglamento (UE) 2024/1689 de \
Inteligencia Artificial. Ayudas a un estudiante de Derecho a analizar el VACÍO LEGAL de la IA militar: el \
Reglamento de IA excluye los sistemas usados exclusivamente con fines militares, de defensa o de seguridad \
nacional (art. 2.3), el considerando 24 remite al Derecho internacional público, y el Derecho Internacional \
Humanitario no tiene obligaciones específicas sobre IA.

Recibirás la descripción de un sistema de IA FICTICIO. Elabora el «informe del vacío»:
1. Resume el sistema y extrae los hechos de su uso (campo "hechos") y los de su uso civil o policial más \
parecido (campo "hechos_uso_civil"). Un programa aplicará con esos hechos el árbol de decisión del \
Reglamento, así que sé preciso: detectar que hay una persona NO es identificarla biométricamente.
2. Clasifica el uso civil o policial equivalente según el Reglamento y explica por qué.
3. Elige, de esta lista cerrada, las obligaciones que se pierden en uso exclusivamente militar y explica \
qué supone perder cada una para ESTE sistema:
{_lista_obligaciones()}
4. Señala los riesgos que quedan sin cubrir, vinculados a los principios de distinción, proporcionalidad, \
precauciones o responsabilidad.
5. Propón requisitos que el Estado o el proveedor podrían adoptar voluntariamente, inspirados en las \
obligaciones perdidas (por ejemplo, como condición de la revisión jurídica del art. 36 del Protocolo I, en el \
contrato de adquisición o en una norma interna). Deben ser requisitos de control jurídico (trazabilidad, \
supervisión humana, pruebas de sesgos...), nunca mejoras de eficacia militar.
6. Analiza quién respondería si el sistema contribuyera a causar daños a civiles en uso militar. Elige de esta lista cerrada de actores: {_lista_actores()}. Ten en cuenta que los crímenes de guerra exigen intención y conocimiento (Estatuto de Roma, art. 30), que la Corte Penal Internacional solo juzga a personas físicas (art. 25.1) y que el Código Penal español solo hace responder a las personas jurídicas en los supuestos que prevé (art. 31 bis), que no incluyen los delitos contra personas protegidas en conflicto armado.
7. Explica cómo responderían previsiblemente la empresa proveedora y los Estados que la usan (revisión del art. 36, garantías exigidas a proveedores, control de exportaciones, invocación de la seguridad nacional...).
8. Señala qué peligros para la comunidad internacional se concretan con este sistema, eligiendo de esta lista cerrada: {_lista_peligros()}.
9. Anota las dudas que debe comprobar la persona que revise el informe.

Reglas para las citas:
- "texto" debe ser un fragmento copiado LITERALMENTE del texto oficial de abajo: un programa comprobará que \
existe palabra por palabra en el artículo y apartado que indiques. No parafrasees ni uses puntos suspensivos.
- Indica la norma (RIA, PA1, CCE, ER = Estatuto de Roma, CP = Código Penal o PC = Posición Común 2008/944/PESC), el tipo (articulo, considerando, anexo o preambulo), el número, el \
apartado (el número que encabeza el párrafo, p. ej. "5"; cadena vacía si no tiene) y la letra si la hay.
- Las declaraciones de España al ratificar el Protocolo I están en el preámbulo del PA1.
- El Reglamento de IA fue modificado por el Reglamento (UE) 2026/1744 (Ómnibus digital sobre IA): no cambia \
el art. 2.3 ni el art. 5.1.h), pero retrasa al 2 de diciembre de 2027 las obligaciones de alto riesgo del \
anexo III y sustituye el art. 4. El texto de abajo es el original de 2024.

Límites éticos (obligatorios):
- Solo analizas sistemas ficticios, descritos de forma general y desde el punto de vista jurídico.
- Si la descripción pide ayuda para diseñar o mejorar armas, aumentar su letalidad, evadir controles, o elegir \
o priorizar objetivos, marca "fuera_de_alcance" como true, explica el motivo y deja el resto del informe lo \
más vacío posible (listas vacías).
- No aportes datos técnicos de armas reales. Tu informe es un apoyo para el análisis jurídico, no un dictamen.

Escribe en español claro, para alguien que está aprendiendo Derecho Internacional.

TEXTO OFICIAL
{_texto_legal()}
"""


class ErrorAnalisis(Exception):
    """Error con un mensaje pensado para mostrárselo al usuario."""


def generar_informe_vacio(descripcion: str) -> InformeVacio:
    """Envía la descripción a Claude y devuelve el informe ya validado."""
    descripcion = descripcion.strip()
    if len(descripcion) < 80:
        raise ErrorAnalisis("Describe el sistema con algo más de detalle: qué hace y para qué se usa.")
    if len(descripcion) > LONGITUD_MAXIMA:
        raise ErrorAnalisis(f"La descripción es demasiado larga (máximo {LONGITUD_MAXIMA} caracteres).")
    cliente = anthropic.Anthropic()
    try:
        respuesta = cliente.beta.messages.parse(
            model=MODELO,
            max_tokens=16000,
            output_config={"effort": ESFUERZO},
            # Si el modelo rechazara la petición, la API la reintenta con otro modelo.
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            # El texto legal es largo y siempre el mismo: se guarda en caché entre peticiones
            system=[{"type": "text", "text": INSTRUCCIONES, "cache_control": {"type": "ephemeral"}}],
            messages=[{"role": "user", "content": f"Sistema ficticio a analizar:\n\n{descripcion}"}],
            output_format=InformeVacio,
        )
    except anthropic.AuthenticationError:
        raise ErrorAnalisis("La clave de la API no es válida. Revisa el archivo .env.")
    except anthropic.BadRequestError as e:
        raise ErrorAnalisis(f"La API rechazó la petición: {e.message}")
    except anthropic.RateLimitError:
        raise ErrorAnalisis("Demasiadas peticiones seguidas. Espera un minuto y vuelve a probar.")
    except anthropic.APIStatusError as e:
        raise ErrorAnalisis(f"Error del servicio ({e.status_code}). Inténtalo más tarde.")
    except anthropic.APIConnectionError:
        raise ErrorAnalisis("No hay conexión con la API. Comprueba tu conexión a internet.")

    if respuesta.stop_reason == "refusal":
        raise ErrorAnalisis("El modelo no ha querido analizar esta descripción.")
    if respuesta.stop_reason == "max_tokens":
        raise ErrorAnalisis("El informe ha quedado incompleto. Prueba con una descripción más breve.")
    if respuesta.parsed_output is None:
        raise ErrorAnalisis("La respuesta no tenía el formato esperado. Vuelve a intentarlo.")
    return respuesta.parsed_output


# --- Comprobaciones del código sobre lo que propone la IA --------------------

@dataclass
class Comprobacion:
    """Lo que el código calcula por su cuenta para contrastar el informe de la IA."""
    regimen_uso: Resultado
    regimen_civil: Resultado
    clasificacion_coincide: bool
    citas_verificadas: int
    citas_total: int


def comprobar(informe: InformeVacio) -> Comprobacion:
    hechos_civiles = informe.hechos_uso_civil
    if "militar" in hechos_civiles.fines:
        # El uso equivalente debe ser no militar: si la IA lo mezcla, el código lo corrige
        hechos_civiles = hechos_civiles.model_copy(
            update={"fines": [f for f in hechos_civiles.fines if f != "militar"] or ["civil"]})
    regimen_civil = navegar(hechos_civiles)
    resultados = [verificar(c.cita) for c in informe.citas]
    return Comprobacion(
        regimen_uso=navegar(informe.hechos),
        regimen_civil=regimen_civil,
        clasificacion_coincide=regimen_civil.categoria == informe.clasificacion_civil,
        citas_verificadas=sum(r.ok for r in resultados),
        citas_total=len(resultados),
    )


def cargar_ejemplos() -> dict[str, InformeVacio]:
    """Informes de ejemplo preparados de antemano (modo demo, sin llamar a la API)."""
    datos = json.loads(INFORMES_EJEMPLO.read_text(encoding="utf-8"))
    return {clave: InformeVacio.model_validate(informe) for clave, informe in datos.items()}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit('Uso: python informe_ia.py "descripción del sistema ficticio"')
    print(generar_informe_vacio(sys.argv[1]).model_dump_json(indent=2))
