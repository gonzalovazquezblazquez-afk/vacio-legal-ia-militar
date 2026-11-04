"""Las empresas dentro del vacío: quién responde si un sistema de IA militar falla, cómo responderían la
empresa y los Estados, y qué peligros supone para la comunidad internacional.

La empresa del escenario es ficticia. Las empresas reales solo aparecen como contexto del sector, con
hechos públicos y sin atribuirles ninguna responsabilidad. Cada cita se verifica con verificar_citas.py.
"""

from dataclasses import dataclass, field
from typing import Literal

from normas import Cita, cita
from obligaciones import PA1_82, PA1_86_2
from regimen import ART_2_3, CCE_3_2, CCE_3_4, CONS_24_DUAL, PA1_36, PA1_48

EMPRESA = "Atalaya Defensa, S.L."  # ficticia: fabrica VIGÍA
ESCENARIO = (
    f"{EMPRESA} (empresa ficticia española) desarrolla VIGÍA y lo vende a unas fuerzas armadas. Durante un "
    "conflicto armado, VIGÍA marca como «vehículo militar» un autobús civil. El analista confía en la detección, "
    "el dato llega a un informe y el autobús acaba siendo atacado. Hay víctimas civiles. Nadie quería atacar a "
    "civiles: el error empezó en la máquina."
)

# --- Citas nuevas -----------------------------------------------------------------------------

PA1_1_1 = cita("PA1", "art. 1.1", "Las Altas Partes contratantes se comprometen a respetar y hacer respetar el presente "
               "Protocolo en toda circunstancia.")
PA1_91 = cita("PA1", "art. 91", "La Parte en conflicto que violare las disposiciones de los Convenios o del presente "
              "Protocolo estará obligada a indemnizar si hubiere lugar a ello. Será responsable de todos los actos "
              "cometidos por las personas que formen parte de sus fuerzas armadas.")
ER_8_2_B_I = cita("ER", "art. 8.2.b", "Dirigir intencionalmente ataques contra la población civil en cuanto tal o "
                  "contra personas civiles que no participen directamente en las hostilidades")
ER_25_1 = cita("ER", "art. 25.1", "De conformidad con el presente Estatuto, la Corte tendrá competencia respecto de las "
               "personas naturales.")
ER_25_3_C = cita("ER", "art. 25.3.c", "Con el propósito de facilitar la comisión de ese crimen, sea cómplice o "
                 "encubridor o colabore de algún modo en la comisión o la tentativa de comisión del crimen, incluso "
                 "suministrado los medios para su comisión")
ER_28 = cita("ER", "art. 28", "Hubiere sabido o, en razón de las circunstancias del momento, hubiere debido saber que "
             "las fuerzas estaban cometiendo esos crímenes")
ER_30 = cita("ER", "art. 30.1", "una persona será penalmente responsable y podrá ser penada por un crimen de la "
             "competencia de la Corte únicamente si los elementos materiales del crimen se realizan con intención y "
             "conocimiento")
CP_28 = cita("CP", "art. 28", "Los que cooperan a su ejecución con un acto sin el cual no se habría efectuado.")
CP_29 = cita("CP", "art. 29", "Son cómplices los que, no hallándose comprendidos en el artículo anterior, cooperan a la "
             "ejecución del hecho con actos anteriores o simultáneos.")
CP_31_BIS = cita("CP", "art. 31 bis.1", "En los supuestos previstos en este Código, las personas jurídicas serán "
                 "penalmente responsables")
CP_611 = cita("CP", "art. 611.1", "Realice u ordene realizar ataques indiscriminados o excesivos o haga objeto a la "
              "población civil de ataques")
CP_615_BIS = cita("CP", "art. 615 bis.2", "Si la conducta anterior se realizara por imprudencia grave, la pena será la "
                  "inferior en uno o dos grados.")
PC_CRITERIO_2 = cita("PC", "art. 2.2", "denegarán una licencia de exportación si existe un riego manifiesto de que la "
                     "tecnología o los equipos militares que se vayan a exportar pudieran usarse para cometer "
                     "violaciones graves del Derecho internacional humanitario")
RIA_12_1 = cita("RIA", "art. 12.1", "Los sistemas de IA de alto riesgo permitirán técnicamente el registro automático de "
                "acontecimientos")
RIA_73_1 = cita("RIA", "art. 73.1", "notificarán cualquier incidente grave a las autoridades de vigilancia del mercado")
RIA_99_4 = cita("RIA", "art. 99.4", "El incumplimiento de cualquiera de las disposiciones que figuran a continuación en "
                "relación con los operadores o los organismos notificados, distintas de los mencionados en el "
                "artículo 5")
RIA_14_5 = cita("RIA", "art. 14.5", "salvo si al menos dos personas físicas con la competencia, formación y autoridad "
                "necesarias han verificado y confirmado por separado dicha identificación")


# --- 1. ¿Quién responde? ---------------------------------------------------------------------

Respuesta = Literal["si", "solo_dolo", "indirecto", "no"]
RESPUESTAS = {
    "si": "Sí responde",
    "solo_dolo": "Solo si hubo intención",
    "indirecto": "Solo indirectamente",
    "no": "No responde",
}


@dataclass
class Actor:
    id: str
    nombre: str
    civil: str  # qué le pasaría si el mismo error ocurriera en uso civil (salvamento)
    militar: Respuesta
    explicacion: str
    citas: list[Cita] = field(default_factory=list)


ACTORES = [
    Actor(
        "estado", "El Estado que usa el sistema",
        "Como responsable del despliegue, debía vigilar el sistema y conservar sus registros, bajo control de la "
        "autoridad.",
        "si",
        "Es el único que responde con seguridad: el Protocolo I le hace responsable de todos los actos de sus "
        "fuerzas armadas y le obliga a indemnizar. Pero es una responsabilidad entre Estados, lenta y política, y "
        "no le exige explicar cómo falló la máquina.",
        [PA1_91, PA1_1_1],
    ),
    Actor(
        "mando", "El mando militar",
        "No aplica.",
        "indirecto",
        "Responde si sabía o debía saber que se iba a cometer un crimen y no lo impidió. En España también por "
        "imprudencia grave. Pero si nadie podía prever el error del sistema, es difícil que haya responsabilidad.",
        [ER_28, PA1_86_2, CP_615_BIS],
    ),
    Actor(
        "analista", "El analista que confió en el sistema",
        "No aplica: en salvamento, el Reglamento exige supervisión humana y formación, pero no castiga al operador.",
        "solo_dolo",
        "Los crímenes de guerra exigen intención y conocimiento. Quien confía de buena fe en una detección errónea "
        "no suele cometer un crimen. Es el centro del problema: el error existe, pero no hay culpable.",
        [ER_30, ER_8_2_B_I, CP_611],
    ),
    Actor(
        "empresa", f"La empresa ({EMPRESA})",
        "Debería notificar el incidente grave a la autoridad y se expondría a multas del Reglamento de IA.",
        "no",
        "En uso militar no tiene obligaciones de IA (art. 2.3). La Corte Penal Internacional solo juzga a personas "
        "físicas. Y en España una empresa solo responde penalmente cuando el Código Penal lo prevé, y no lo prevé "
        "para los delitos contra personas protegidas en conflicto armado (arts. 608 a 614 bis). Puede quedar "
        "responsabilidad contractual o civil, que este proyecto no analiza.",
        [ART_2_3, ER_25_1, CP_31_BIS],
    ),
    Actor(
        "directivos", "Directivos e ingenieros de la empresa",
        "Pueden afrontar consecuencias laborales o contractuales; el Reglamento sanciona a la empresa.",
        "solo_dolo",
        "Solo responderían como cómplices o cooperadores si hubieran contribuido sabiendo, o con el propósito de "
        "facilitar el crimen: por ejemplo, vendiendo el sistema a sabiendas de que se usaría contra civiles. Un "
        "fallo técnico no basta.",
        [ER_25_3_C, CP_28, CP_29],
    ),
]
ACTORES_POR_ID = {a.id: a for a in ACTORES}

CONCLUSION_ESCENARIO = (
    "En uso civil, el error activaría una cadena de controles: notificación del incidente, investigación de la "
    "autoridad, multas a la empresa y derecho de los afectados a una explicación. En uso militar, la "
    "responsabilidad se diluye: el Estado responde de forma genérica, las personas solo si hubo intención y la "
    "empresa queda prácticamente fuera. Es el «hueco de responsabilidad» de la IA militar."
)
CITAS_CIVIL = [RIA_73_1, RIA_99_4]


# --- 2. Cómo responderían la empresa y los Estados -----------------------------------------------

@dataclass
class Reaccion:
    quien: Literal["empresa", "estados"]
    titulo: str
    explicacion: str
    citas: list[Cita] = field(default_factory=list)


REACCIONES = [
    Reaccion(
        "empresa", "Vender solo a defensa para quedar fuera del Reglamento",
        "Si comercializa VIGÍA exclusivamente para fines militares, no tiene obligaciones de IA. Si lo vende "
        "también a usos civiles (uso dual), sí. El vacío crea un incentivo a separar las líneas de producto.",
        [ART_2_3, CONS_24_DUAL],
    ),
    Reaccion(
        "empresa", "Adoptar controles voluntarios como ventaja comercial",
        "Guardar registros de cada detección, exigir confirmación humana y permitir auditorías. Para una empresa "
        "que quiere vender a democracias, demostrar trazabilidad y control humano puede ser un argumento de "
        "venta, y protege a sus directivos si algo sale mal.",
        [RIA_12_1, RIA_14_5],
    ),
    Reaccion(
        "empresa", "Trasladar el riesgo al cliente por contrato",
        "Cláusulas que limitan el uso permitido y hacen al Estado responsable del uso final. Reducen el riesgo "
        "de la empresa, pero no resuelven el de las víctimas.",
    ),
    Reaccion(
        "estados", "Revisar jurídicamente los sistemas antes de usarlos",
        "La revisión del art. 36 es la herramienta más clara. Un Estado puede decidir aplicarla también a "
        "sistemas de apoyo a la decisión como VIGÍA y exigir en ella registros, pruebas de sesgos y supervisión "
        "humana, con el apoyo de sus asesores jurídicos.",
        [PA1_36, PA1_82],
    ),
    Reaccion(
        "estados", "Exigir garantías a sus proveedores",
        "Los Estados se comprometen a «respetar y hacer respetar» el Protocolo I. Pueden traducirlo en "
        "requisitos de contratación: quien no garantice trazabilidad, no vende.",
        [PA1_1_1],
    ),
    Reaccion(
        "estados", "Controlar las exportaciones",
        "En la UE, los Estados deben denegar la exportación de tecnología militar si hay un riesgo manifiesto de "
        "que se use para violaciones graves del Derecho internacional humanitario. Es un control del Estado, no "
        "de la empresa, y depende de que el sistema figure como tecnología militar.",
        [PC_CRITERIO_2],
    ),
    Reaccion(
        "estados", "Invocar la seguridad nacional",
        "La tendencia contraria: mantener en secreto qué sistemas se usan y cómo. El Convenio del Consejo de "
        "Europa permite no aplicarse a la seguridad nacional y excluye la defensa.",
        [CCE_3_2, CCE_3_4],
    ),
]


# --- 3. Peligros para la comunidad internacional -------------------------------------------------

@dataclass
class Peligro:
    id: str
    nombre: str
    gravedad: Literal["alta", "media"]
    explicacion: str
    citas: list[Cita] = field(default_factory=list)


PELIGROS = [
    Peligro(
        "hueco_responsabilidad", "Hueco de responsabilidad", "alta",
        "Los errores de la máquina no encajan en un Derecho penal pensado para la intención humana. Si nadie "
        "responde, nadie tiene incentivos para evitar el siguiente error.",
        [ER_30, ER_25_1, CP_31_BIS],
    ),
    Peligro(
        "distincion", "Erosión del principio de distinción a escala", "alta",
        "Un sesgo en los datos no produce un error aislado, sino miles iguales. Si el sistema confunde a un tipo "
        "de civil con un combatiente, lo hará siempre.",
        [PA1_48],
    ),
    Peligro(
        "opacidad", "Opacidad", "alta",
        "Sin registros ni inscripción en ningún registro, ni siquiera reservado, ni la comunidad internacional ni "
        "los tribunales pueden saber qué sistemas se usan ni cómo fallan.",
        [RIA_12_1],
    ),
    Peligro(
        "proliferacion", "Proliferación por exportación", "media",
        "El mismo software se copia y se vende con facilidad. Los controles europeos obligan a los Estados de la "
        "UE, pero no a todos los vendedores ni a todos los compradores del mundo.",
        [PC_CRITERIO_2],
    ),
    Peligro(
        "fragmentacion", "Fragmentación y carrera tecnológica", "media",
        "Sin un tratado que cubra la defensa, cada Estado fija sus propias reglas. La presión por no quedarse "
        "atrás empuja a rebajar controles.",
        [CCE_3_4],
    ),
    Peligro(
        "poder_privado", "Poder privado sin estatuto propio", "media",
        "El Derecho humanitario obliga a los Estados y a las partes en conflicto, y el penal a las personas. Las "
        "empresas que diseñan sistemas decisivos para la guerra no tienen obligaciones propias en ninguno de los "
        "dos.",
        [PA1_1_1, ER_25_1],
    ),
]
PELIGROS_POR_ID = {p.id: p for p in PELIGROS}


# --- Contexto real del sector (hechos públicos, sin análisis de responsabilidad) ----------------

CONTEXTO_SECTOR = [
    ("Palantir", "En mayo de 2024 el Ejército de EE. UU. le adjudicó un contrato de 480 millones de dólares para "
                 "ampliar Maven Smart System, su plataforma de IA para uso militar.",
     "https://defensescoop.com/2024/05/29/palantir-480-million-army-contract-maven-smart-system-artificial-intelligence"),
    ("Helsing", "La empresa alemana de IA para defensa captó 600 millones de euros en junio de 2025, hasta "
                "unos 1.370 millones en total.",
     "https://www.munich-startup.de/news/helsing-secures-additional-600-million-euros"),
    ("The Technological Republic", "Alex Karp (consejero delegado de Palantir) y Nicholas Zamiska defienden en "
                                   "este libro (Crown, febrero de 2025) que las empresas tecnológicas vuelvan a "
                                   "colaborar con la defensa de Occidente.",
     "https://sites.prh.com/technologicalrepublicpressrelease"),
]

TODAS_LAS_CITAS = (
    [c for a in ACTORES for c in a.citas] + CITAS_CIVIL + [c for r in REACCIONES for c in r.citas]
    + [c for p in PELIGROS for c in p.citas]
)
