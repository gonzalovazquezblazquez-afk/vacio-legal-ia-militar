"""Navegador del régimen jurídico: qué ley se aplica a un sistema de IA según para qué se use.

Es lógica de código, sin IA: recorre el árbol de decisión del Reglamento de IA paso a paso y
cita en cada paso el artículo que lo justifica. Las citas se comprueban contra el texto oficial.

    .venv/bin/python regimen.py      (muestra el resultado de los casos de ejemplo)
"""

from dataclasses import dataclass, field
from typing import Literal

from pydantic import BaseModel, Field

from normas import Cita, cita

Fin = Literal["civil", "policial", "militar"]
NOMBRES_FINES = {
    "civil": "Civil (p. ej., salvamento o protección civil)",
    "policial": "Policial (garantía del cumplimiento del Derecho)",
    "militar": "Militar, de defensa o de seguridad nacional",
}
EXCEPCIONES = {
    "ninguna": "Ninguna",
    "victimas": "Buscar víctimas concretas de secuestro o trata, o personas desaparecidas",
    "amenaza": "Prevenir una amenaza inminente para la vida o un atentado terrorista",
    "sospechoso": "Localizar a un sospechoso de un delito grave del anexo II",
}


class Hechos(BaseModel):
    """Lo que hay que saber del sistema para clasificarlo. La IA lo extrae de la descripción; en el
    navegador lo contesta la persona."""
    fines: list[Fin] = Field(description="Para qué se introduce en el mercado o se usa. Varios fines = uso dual")
    identificacion_biometrica: bool = Field(
        description="Identifica a personas concretas comparando sus datos biométricos (p. ej., la cara) con una "
                    "base de datos. Detectar que hay «una persona» NO es identificarla")
    tiempo_real: bool = Field(description="La identificación se produce sin demora significativa")
    espacio_publico: bool = Field(description="Se usa en lugares a los que puede acceder cualquiera (calles, playas...)")
    excepcion_policial: Literal[tuple(EXCEPCIONES)] = Field(  # type: ignore[valid-type]
        description="Si es identificación biométrica policial en tiempo real, para qué objetivo concreto")
    emergencias: bool = Field(
        description="Sirve para enviar o priorizar el envío de servicios de emergencia (rescate, bomberos, sanitarios)")
    policial_anexo_iii_6: bool = Field(
        description="La policía lo usa para valorar pruebas, el riesgo de que alguien cometa un delito o sea víctima, "
                    "o para elaborar perfiles")
    tarea_preparatoria: bool = Field(
        description="Solo hace una tarea de procedimiento limitada o preparatoria y no influye sustancialmente "
                    "en la decisión humana")


Categoria = Literal["fuera", "prohibido", "excepcion_autorizada", "alto_riesgo", "posible_excepcion_6_3", "minimo"]
CATEGORIAS = {
    "fuera": "Fuera del Reglamento de IA",
    "prohibido": "Práctica prohibida",
    "excepcion_autorizada": "Prohibido salvo excepción autorizada",
    "alto_riesgo": "Alto riesgo",
    "posible_excepcion_6_3": "Anexo III, con posible excepción del art. 6.3",
    "minimo": "Riesgo mínimo",
}


@dataclass
class Paso:
    pregunta: str
    respuesta: str
    explicacion: str
    citas: list[Cita] = field(default_factory=list)


@dataclass
class Resultado:
    categoria: Categoria
    pasos: list[Paso]
    uso_militar_excluido: bool  # hay un uso militar, y ese uso queda fuera del Reglamento

    @property
    def dentro(self) -> bool:
        return self.categoria != "fuera"

    @property
    def titular(self) -> str:
        return CATEGORIAS[self.categoria]


# --- Citas del árbol de decisión (cada una se verifica contra el texto oficial) -------------------

ART_2_1 = cita("RIA", "art. 2.1.a", "los proveedores que introduzcan en el mercado o pongan en servicio sistemas de IA")
ART_2_1_B = cita("RIA", "art. 2.1.b", "los responsables del despliegue de sistemas de IA que estén establecidos o ubicados en la Unión")
ART_2_3 = cita("RIA", "art. 2.3", "El presente Reglamento no se aplicará a los sistemas de IA que, y en la medida en que, se "
               "introduzcan en el mercado, se pongan en servicio o se utilicen, con o sin modificaciones, exclusivamente "
               "con fines militares, de defensa o de seguridad nacional, independientemente del tipo de entidad que "
               "lleve a cabo estas actividades.")
CONS_24_DIP = cita("RIA", "cons. 24", "están sujetas al Derecho internacional público que, por lo tanto, es el marco jurídico "
                   "más adecuado para la regulación de los sistemas de IA en el contexto del uso de la fuerza letal y de "
                   "otros sistemas de IA en el contexto de las actividades militares y de defensa")
CONS_24_DUAL = cita("RIA", "cons. 24", "Los sistemas de IA introducidos en el mercado o puestos en servicio para un fin "
                    "excluido, a saber, militar, de defensa o de seguridad nacional, y uno o varios fines no excluidos, "
                    "como fines civiles o de garantía del cumplimiento del Derecho, entran en el ámbito de aplicación "
                    "del presente Reglamento y los proveedores de dichos sistemas deben garantizar el cumplimiento del "
                    "presente Reglamento.")
CONS_24_USO_MILITAR = cita("RIA", "cons. 24", "utilicen sistemas de IA con fines de seguridad nacional, militares y de "
                           "defensa, cuyo uso está excluido del ámbito de aplicación del presente Reglamento")
CONS_24_REUTILIZADO = cita("RIA", "cons. 24", "Un sistema de IA introducido en el mercado con fines civiles o de garantía "
                           "del cumplimiento del Derecho que se utilice, con o sin modificaciones, con fines militares, de "
                           "defensa o de seguridad nacional no debe entrar en el ámbito de aplicación del presente "
                           "Reglamento")
CONS_24_VUELTA = cita("RIA", "cons. 24", "se utilizara temporal o permanentemente fuera de estos ámbitos con otros fines "
                      "(por ejemplo, con fines civiles o humanitarios, de garantía del cumplimiento del Derecho o de "
                      "seguridad pública), dicho sistema entraría en el ámbito de aplicación del presente Reglamento")
DEF_IBR = cita("RIA", "art. 3.41", "un sistema de IA destinado a identificar a las personas físicas sin su participación "
               "activa y generalmente a distancia comparando sus datos biométricos con los que figuran en una base de "
               "datos de referencia")
DEF_TIEMPO_REAL = cita("RIA", "art. 3.42", "la recogida de los datos biométricos, la comparación y la identificación se "
                       "producen sin una demora significativa")
DEF_ESPACIO = cita("RIA", "art. 3.44", "cualquier lugar físico, de propiedad privada o pública, al que pueda acceder un "
                   "número indeterminado de personas físicas")
ART_5_1_H = cita("RIA", "art. 5.1.h", "el uso de sistemas de identificación biométrica remota «en tiempo real» en espacios "
                 "de acceso público con fines de garantía del cumplimiento del Derecho, salvo y en la medida en que dicho "
                 "uso sea estrictamente necesario para alcanzar uno o varios de los objetivos siguientes")
ART_5_2 = cita("RIA", "art. 5.2", "solo se autorizará si la autoridad garante del cumplimiento del Derecho ha completado una "
               "evaluación de impacto relativa a los derechos fundamentales según lo dispuesto en el artículo 27 y ha "
               "registrado el sistema en la base de datos de la UE de conformidad con el artículo 49")
ART_5_3 = cita("RIA", "art. 5.3", "estará supeditado a la concesión de una autorización previa por parte de una autoridad "
               "judicial o una autoridad administrativa independiente cuya decisión sea vinculante")
ART_6_2 = cita("RIA", "art. 6.2", "también se considerarán de alto riesgo los sistemas de IA contemplados en el anexo III.")
ART_6_3 = cita("RIA", "art. 6.3", "no se considerará de alto riesgo cuando no plantee un riesgo importante de causar un "
               "perjuicio a la salud, la seguridad o los derechos fundamentales de las personas físicas, también al no "
               "influir sustancialmente en el resultado de la toma de decisiones")
ART_6_4 = cita("RIA", "art. 6.4", "El proveedor que considere que un sistema de IA contemplado en el anexo III no es de alto "
               "riesgo documentará su evaluación antes de que dicho sistema sea introducido en el mercado o puesto en "
               "servicio.")
ANEXO_III_1_A = cita("RIA", "anexo III.1.a", "Sistemas de identificación biométrica remota")
ANEXO_III_5_D = cita("RIA", "anexo III.5.d", "para el envío o el establecimiento de prioridades en el envío de servicios de "
                     "primera intervención en situaciones de emergencia, por ejemplo, policía, bomberos y servicios de "
                     "asistencia médica")
ANEXO_III_6 = cita("RIA", "anexo III.6", "Garantía del cumplimiento del Derecho, en la medida en que su uso esté permitido "
                   "por el Derecho de la Unión o nacional aplicable")
ART_113_PROHIBICIONES = cita("RIA", "art. 113", "los capítulos I y II serán aplicables a partir del 2 de febrero de 2025")
OMN_CALENDARIO = cita("OMN", "art. 1", "2 de diciembre de 2027 en lo que respecta a los sistemas de IA clasificados como de "
                      "alto riesgo en virtud del artículo 6, apartado 2, y el anexo III")
OMN_ALFABETIZACION = cita("OMN", "art. 1", "Los proveedores y responsables del despliegue de sistemas de IA adoptarán medidas "
                          "para apoyar la promoción de la alfabetización en materia de IA de su personal")
CCE_3_4 = cita("CCE", "art. 3.4", "No entran en el ámbito de aplicación del presente Convenio las materias relativas a la "
               "defensa nacional.")
CCE_3_2 = cita("CCE", "art. 3.2", "Las Partes no estarán obligadas a aplicar el presente Convenio a las actividades en el "
               "marco del ciclo de vida de los sistemas de inteligencia artificial relacionadas con la protección de sus "
               "intereses de seguridad nacional")
PA1_36 = cita("PA1", "art. 36", "Cuando una Alta Parte contratante estudie, desarrolle, adquiera o adopte una nueva arma, o "
              "nuevos medios o métodos de guerra, tendrá la obligación de determinar si su empleo, en ciertas condiciones "
              "o en todas las circunstancias, estaría prohibido por el presente Protocolo o por cualquier otra norma de "
              "derecho internacional aplicable a esa Alta Parte contratante.")
PA1_48 = cita("PA1", "art. 48", "las Partes en conflicto harán distinción en todo momento entre población civil y "
              "combatientes, y entre bienes de carácter civil y objetivos militares")
PA1_57 = cita("PA1", "art. 57.2.a", "hacer todo lo que sea factible para verificar que los objetivos que se proyecta atacar "
              "no son personas civiles ni bienes de carácter civil")


def navegar(hechos: Hechos) -> Resultado:
    pasos: list[Paso] = []
    fines = set(hechos.fines)
    no_militares = fines - {"militar"}
    hay_militar = "militar" in fines

    # 1. Ámbito de aplicación: la exclusión militar solo vale si el uso es EXCLUSIVAMENTE militar
    if hay_militar and not no_militares:
        pasos.append(Paso(
            "¿Entra en el Reglamento de IA?",
            "No: uso exclusivamente militar, de defensa o de seguridad nacional",
            "El art. 2.3 excluye los sistemas que se usan exclusivamente con estos fines, sea quien sea quien los use "
            "(un ejército o una empresa privada). La exclusión depende del uso, no del origen: aunque el sistema se "
            "hubiera vendido antes para fines civiles, su uso militar queda fuera.",
            [ART_2_3, CONS_24_REUTILIZADO],
        ))
        pasos.append(Paso(
            "Entonces, ¿qué Derecho se aplica?",
            "El Derecho Internacional Público, en especial el Derecho Internacional Humanitario",
            "El considerando 24 remite al Derecho internacional público como «marco jurídico más adecuado». Pero ese "
            "Derecho no tiene normas específicas sobre IA: quedan los principios generales (distinción, precauciones) "
            "y la revisión jurídica de armas nuevas del art. 36 del Protocolo Adicional I, que solo alcanza a armas y "
            "«medios o métodos de guerra».",
            [CONS_24_DIP, PA1_36, PA1_48, PA1_57],
        ))
        pasos.append(Paso(
            "¿Y el Convenio Marco del Consejo de Europa sobre IA?",
            "Tampoco: excluye la defensa nacional",
            "El primer tratado internacional vinculante sobre IA deja fuera las materias de defensa nacional "
            "(art. 3.4) y permite a los Estados no aplicarlo a la seguridad nacional (art. 3.2).",
            [CCE_3_4, CCE_3_2],
        ))
        pasos.append(Paso(
            "¿Y si el mismo sistema vuelve a usarse para fines civiles o policiales?",
            "Entonces vuelve a entrar en el Reglamento",
            "Si un sistema militar se usa, aunque sea temporalmente, con fines civiles, humanitarios o policiales, "
            "quien lo use así debe cumplir el Reglamento.",
            [CONS_24_VUELTA],
        ))
        return Resultado("fuera", pasos, uso_militar_excluido=True)

    if hay_militar:
        pasos.append(Paso(
            "¿Entra en el Reglamento de IA?",
            "Sí: es un sistema de uso dual",
            "Se comercializa para un fin militar y también para fines civiles o policiales. El considerando 24 aclara "
            "que entonces el proveedor debe cumplir el Reglamento. Ojo: el uso que haga el ejército de ese mismo "
            "sistema sigue fuera; lo que entra es el sistema para sus usos no militares.",
            [CONS_24_DUAL, CONS_24_USO_MILITAR],
        ))
    else:
        pasos.append(Paso(
            "¿Entra en el Reglamento de IA?",
            "Sí: uso " + " y ".join(sorted(no_militares)),
            "El Reglamento se aplica a quienes comercializan el sistema (proveedores) y a quienes lo usan en la Unión "
            "(responsables del despliegue). Si mañana se usara exclusivamente con fines militares, ese uso quedaría "
            "fuera.",
            [ART_2_1, ART_2_1_B, CONS_24_REUTILIZADO],
        ))

    # 2. Prácticas prohibidas (art. 5): identificación biométrica policial en tiempo real en la calle
    biometria_policial_tr = (hechos.identificacion_biometrica and hechos.tiempo_real and hechos.espacio_publico
                             and "policial" in no_militares)
    categoria: Categoria
    if biometria_policial_tr and hechos.excepcion_policial == "ninguna":
        pasos.append(Paso(
            "¿Es una práctica prohibida?",
            "Sí: identificación biométrica remota en tiempo real, en espacios públicos, con fines policiales",
            "El art. 5.1.h) la prohíbe salvo para tres objetivos tasados (víctimas o desaparecidos, amenaza "
            "inminente o atentado terrorista, sospechosos de delitos graves). No se ha indicado ninguno.",
            [DEF_IBR, DEF_TIEMPO_REAL, DEF_ESPACIO, ART_5_1_H],
        ))
        pasos.append(_paso_calendario(prohibido=True))
        return Resultado("prohibido", pasos, uso_militar_excluido=hay_militar)
    if biometria_policial_tr:
        pasos.append(Paso(
            "¿Es una práctica prohibida?",
            f"En principio sí, pero cabe la excepción: «{EXCEPCIONES[hechos.excepcion_policial]}»",
            "Solo puede usarse si es estrictamente necesario para ese objetivo, con autorización previa de un juez o "
            "de una autoridad administrativa independiente, una evaluación de impacto en derechos fundamentales y el "
            "registro del sistema. Además es de alto riesgo, con todas sus obligaciones.",
            [ART_5_1_H, ART_5_2, ART_5_3],
        ))
        categoria = "excepcion_autorizada"
    else:
        pasos.append(Paso(
            "¿Es una práctica prohibida?",
            "No",
            "No es identificación biométrica remota policial en tiempo real en espacios públicos ni otra práctica "
            "del art. 5. Recuerda: detectar que hay una persona o un vehículo no es identificar a nadie.",
            [DEF_IBR],
        ))
        categoria = "minimo"

    # 3. Alto riesgo (art. 6.2 y anexo III)
    motivos: list[tuple[str, Cita]] = []
    if hechos.identificacion_biometrica:
        motivos.append(("identificación biométrica remota (anexo III, punto 1.a)", ANEXO_III_1_A))
    if hechos.emergencias and no_militares:
        motivos.append(("envío o priorización de servicios de emergencia (anexo III, punto 5.d)", ANEXO_III_5_D))
    if hechos.policial_anexo_iii_6 and "policial" in no_militares:
        motivos.append(("usos policiales del anexo III, punto 6", ANEXO_III_6))

    if motivos:
        nombres = "; ".join(m for m, _ in motivos)
        if hechos.tarea_preparatoria and not hechos.identificacion_biometrica and categoria == "minimo":
            pasos.append(Paso(
                "¿Es de alto riesgo?",
                f"Está en el anexo III ({nombres}), pero podría aplicarse la excepción del art. 6.3",
                "Si de verdad solo hace una tarea preparatoria y no influye sustancialmente en la decisión, el "
                "proveedor puede considerar que no es de alto riesgo, pero debe documentarlo antes de "
                "comercializarlo. Es una valoración delicada: conviene revisarla con cuidado.",
                [ART_6_2, ART_6_3, ART_6_4] + [c for _, c in motivos],
            ))
            categoria = "posible_excepcion_6_3"
        else:
            pasos.append(Paso(
                "¿Es de alto riesgo?",
                f"Sí: {nombres}",
                "Los sistemas del anexo III son de alto riesgo. Deben cumplir los requisitos de gestión de riesgos, "
                "datos, registros, transparencia, supervisión humana y precisión, entre otros (pestaña «Lo que "
                "desaparece»).",
                [ART_6_2] + [c for _, c in motivos],
            ))
            if categoria == "minimo":
                categoria = "alto_riesgo"
    else:
        pasos.append(Paso(
            "¿Es de alto riesgo?",
            "No, con los datos indicados",
            "No encaja en ninguno de los usos del anexo III que revisa esta herramienta. Le quedan las obligaciones "
            "generales, como promover la alfabetización en IA de su personal.",
            [ART_6_2, OMN_ALFABETIZACION],
        ))

    pasos.append(_paso_calendario(prohibido=categoria == "excepcion_autorizada"))
    if hay_militar:
        pasos.append(Paso(
            "¿Y su uso militar?",
            "Ese uso sigue fuera del Reglamento",
            "Aunque el sistema esté dentro por sus usos civiles o policiales, el ejército puede usarlo con fines "
            "militares sin las obligaciones del Reglamento. Para ese uso solo queda el Derecho Internacional "
            "Humanitario.",
            [CONS_24_USO_MILITAR, CONS_24_DIP],
        ))
    return Resultado(categoria, pasos, uso_militar_excluido=hay_militar)


def _paso_calendario(prohibido: bool) -> Paso:
    return Paso(
        "¿Desde cuándo se aplica?",
        "Prohibiciones: desde el 2 de febrero de 2025. Alto riesgo del anexo III: desde el 2 de diciembre de 2027",
        "El Reglamento de IA se aplica por fases. El Ómnibus digital sobre IA (Reglamento (UE) 2026/1744) retrasó "
        "las obligaciones de alto riesgo del anexo III, que iban a aplicarse el 2 de agosto de 2026."
        + (" La prohibición del art. 5 ya está en vigor." if prohibido else ""),
        [ART_113_PROHIBICIONES, OMN_CALENDARIO],
    )


def con_fines(hechos: Hechos, fines: list[Fin]) -> Hechos:
    """El mismo sistema con otros fines: sirve para preguntar «¿y si se usara para…?»."""
    return hechos.model_copy(update={"fines": fines})


TODAS_LAS_CITAS = [valor for nombre, valor in dict(globals()).items() if isinstance(valor, Cita)]


if __name__ == "__main__":
    from casos import CASOS

    for caso in CASOS:
        resultado = navegar(caso.hechos)
        print(f"\n## {caso.titulo}: {resultado.titular}")
        for paso in resultado.pasos:
            print(f"- {paso.pregunta} → {paso.respuesta}")
