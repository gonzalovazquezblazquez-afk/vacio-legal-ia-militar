"""Comparador «lo que desaparece»: las obligaciones de un sistema de IA de alto riesgo y qué queda
de cada una cuando el mismo sistema se usa exclusivamente con fines militares.

Son datos escritos a mano a partir del texto oficial; cada cita se verifica con verificar_citas.py.
"""

from dataclasses import dataclass, field
from typing import Literal

from normas import Cita, cita
from regimen import ART_5_1_H, OMN_ALFABETIZACION, PA1_36, PA1_48, PA1_57

EstadoMilitar = Literal["no", "indirecto", "parcial"]
ESTADOS_MILITAR = {
    "no": "No existe",
    "indirecto": "Solo indirectamente",
    "parcial": "Parcialmente",
}


@dataclass
class Obligacion:
    id: str
    grupo: str
    nombre: str
    que_exige: str  # en lenguaje sencillo
    cita: Cita
    policial: str  # cómo se aplica en uso policial (si hay particularidades)
    militar: EstadoMilitar
    militar_explicacion: str
    citas_militar: list[Cita] = field(default_factory=list)
    articulo: str = ""  # referencia breve, si no basta con la de la cita

    @property
    def articulo_corto(self) -> str:
        """Referencia breve para las tablas: «art. 9.1»."""
        return self.articulo or self.cita.referencia.replace(" del Reglamento de IA", "")


# --- Citas del Derecho Internacional Humanitario y del Convenio del Consejo de Europa ----------

PA1_35_1 = cita("PA1", "art. 35.1", "el derecho de las Partes en conflicto a elegir los métodos o medios de hacer la guerra "
                "no es ilimitado")
PA1_35_2 = cita("PA1", "art. 35.2", "Queda prohibido el empleo de armas, proyectiles, materias y métodos de hacer la guerra "
                "de tal índole que causen males superfluos o sufrimientos innecesarios.")
PA1_51_4 = cita("PA1", "art. 51.4.b", "los que emplean métodos o medios de combate que no pueden dirigirse contra un "
                "objetivo militar concreto")
PA1_51_5 = cita("PA1", "art. 51.5.b", "que serían excesivos en relación con la ventaja militar concreta y directa prevista")
PA1_57_2_B = cita("PA1", "art. 57.2.b", "un ataque será suspendido o anulado si se advierte que el objetivo no es militar")
PA1_82 = cita("PA1", "art. 82", "se disponga de asesores jurídicos que asesoren a los comandantes militares, al nivel "
              "apropiado, acerca de la aplicación de los Convenios y del presente Protocolo")
PA1_85_3 = cita("PA1", "art. 85.3", "se considerarán infracciones graves del presente Protocolo los actos siguientes, "
                "cuando se cometan intencionalmente")
PA1_86_2 = cita("PA1", "art. 86.2", "si éstos sabían o poseían información que les permitiera concluir, en las "
                "circunstancias del momento, que ese subordinado estaba cometiendo o iba a cometer tal infracción")
PA1_87_1 = cita("PA1", "art. 87.1", "exigirán que los jefes militares, en cuanto se refiere a los miembros de las fuerzas "
                "armadas que están a sus órdenes y a las demás personas que se encuentren bajo su autoridad, impidan las "
                "infracciones de los Convenios y del presente Protocolo")
PA1_DECL_CONVENCIONALES = cita("PA1", "preambulo", "Entiende que este protocolo, en su ámbito específico, se aplica "
                               "exclusivamente a las armas convencionales")
PA1_DECL_INFORMACION = cita("PA1", "preambulo", "no puede necesariamente ser tomada más que sobre la base de "
                            "informaciones pertinentes disponibles en el momento considerado")
CCE_16_1 = cita("CCE", "art. 16.1", "adoptará o mantendrá medidas para la identificación, evaluación, prevención y "
                "mitigación de los riesgos que plantean los sistemas de inteligencia artificial")
CCE_8 = cita("CCE", "art. 8", "requisitos adecuados de transparencia y supervisión adaptados a los contextos y riesgos "
             "específicos")


OBLIGACIONES = [
    # --- Para cualquier sistema de IA ------------------------------------------------------------
    Obligacion(
        "alfabetizacion", "Para cualquier sistema de IA", "Formación en IA del personal",
        "Quien desarrolla o usa el sistema debe promover que su personal entienda cómo funciona y sus límites.",
        OMN_ALFABETIZACION,
        "Igual que en uso civil.",
        "no", "No hay un deber equivalente de formación en IA. El art. 87.2 del Protocolo I obliga a enseñar el "
              "Derecho humanitario a las tropas, pero no a entender los sistemas que usan.",
        articulo="art. 4 (redacción del Ómnibus)",
    ),
    Obligacion(
        "prohibiciones", "Para cualquier sistema de IA", "Prácticas de IA prohibidas",
        "Algunos usos están vetados, como la identificación biométrica policial en tiempo real en la calle "
        "(salvo excepciones tasadas).",
        ART_5_1_H,
        "Es el ámbito donde más pesan las prohibiciones del art. 5.",
        "indirecto", "No hay ninguna prohibición específica de usos de IA. Solo las prohibiciones generales de "
                     "armas y métodos: males superfluos y ataques indiscriminados.",
        [PA1_35_2, PA1_51_4],
    ),
    # --- Antes de usarlo ------------------------------------------------------------------------
    Obligacion(
        "gestion_riesgos", "Antes de usarlo", "Sistema de gestión de riesgos",
        "Identificar, evaluar y reducir los riesgos del sistema durante toda su vida, no solo una vez.",
        cita("RIA", "art. 9.1", "Se establecerá, implantará, documentará y mantendrá un sistema de gestión de riesgos "
             "en relación con los sistemas de IA de alto riesgo."),
        "Igual que en uso civil.",
        "parcial", "La revisión del art. 36 obliga a comprobar si un arma o «medio o método de guerra» nuevo es "
                   "legal. Pero es una revisión jurídica puntual, nacional y sin publicidad, no un proceso continuo; "
                   "y es discutible que alcance a un sistema que solo detecta y no dispara.",
        [PA1_36],
    ),
    Obligacion(
        "datos", "Antes de usarlo", "Calidad de los datos y control de sesgos",
        "Los datos de entrenamiento deben ser adecuados y revisarse para detectar y corregir sesgos.",
        cita("RIA", "art. 10.2.f", "el examen atendiendo a posibles sesgos que puedan afectar a la salud y la seguridad "
             "de las personas, afectar negativamente a los derechos fundamentales"),
        "Igual que en uso civil.",
        "no", "Ninguna norma regula los datos. Un sesgo que haga confundir civiles con combatientes afecta "
              "directamente al principio de distinción, pero nada obliga a buscarlo antes.",
        [PA1_48],
    ),
    Obligacion(
        "documentacion", "Antes de usarlo", "Documentación técnica",
        "Un expediente que explique cómo está hecho el sistema y demuestre que cumple.",
        cita("RIA", "art. 11.1", "La documentación técnica de un sistema de IA de alto riesgo se elaborará antes de su "
             "introducción en el mercado o puesta en servicio, y se mantendrá actualizada."),
        "Igual que en uso civil.",
        "no", "No existe. Si el Estado hace la revisión del art. 36, documentará sus conclusiones, pero el Protocolo "
              "no dice cómo.",
    ),
    Obligacion(
        "calidad", "Antes de usarlo", "Sistema de gestión de la calidad",
        "Procedimientos escritos del proveedor para diseñar, probar y corregir el sistema.",
        cita("RIA", "art. 17.1", "Los proveedores de sistemas de IA de alto riesgo establecerán un sistema de gestión de "
             "la calidad que garantice el cumplimiento del presente Reglamento."),
        "Igual que en uso civil.",
        "no", "No existe.",
    ),
    Obligacion(
        "conformidad", "Antes de usarlo", "Evaluación de la conformidad",
        "Antes de comercializarlo hay que comprobar formalmente que cumple todos los requisitos.",
        cita("RIA", "art. 43.2", "los proveedores se atendrán al procedimiento de evaluación de la conformidad "
             "fundamentado en un control interno"),
        "Para la identificación biométrica (anexo III, punto 1) puede exigirse además un organismo externo.",
        "parcial", "Lo más parecido es la revisión jurídica del art. 36, que hace el propio Estado, sin control "
                   "externo y sin obligación de publicar el resultado.",
        [PA1_36],
    ),
    Obligacion(
        "impacto_derechos", "Antes de usarlo", "Evaluación de impacto en derechos fundamentales",
        "Las administraciones públicas deben analizar a quién puede perjudicar el sistema antes de usarlo.",
        cita("RIA", "art. 27.1", "llevarán a cabo una evaluación del impacto que la utilización de dichos sistemas puede "
             "tener en los derechos fundamentales"),
        "Obligatoria para la policía, como organismo público. Para la identificación biométrica en tiempo real "
        "es requisito previo (art. 5.2).",
        "indirecto", "El juicio de proporcionalidad del Derecho humanitario se hace ataque por ataque (daño civil "
                     "previsto frente a ventaja militar), no sobre el sistema antes de desplegarlo.",
        [PA1_51_5],
    ),
    Obligacion(
        "registro_ue", "Antes de usarlo", "Registro en la base de datos de la UE",
        "El sistema queda inscrito en un registro europeo, de modo que se sabe que existe.",
        cita("RIA", "art. 49.1", "registrarán su sistema y a ellos mismos en la base de datos de la UE a que se refiere el "
             "artículo 71"),
        "Se inscribe en una sección segura y no pública del registro (art. 49.4): hay control, aunque no publicidad.",
        "no", "No existe ningún registro, ni siquiera reservado.",
    ),
    # --- Mientras funciona ----------------------------------------------------------------------
    Obligacion(
        "registros", "Mientras funciona", "Registros automáticos (trazabilidad)",
        "El sistema debe guardar automáticamente lo que hace, para poder reconstruir después qué pasó.",
        cita("RIA", "art. 12.1", "Los sistemas de IA de alto riesgo permitirán técnicamente el registro automático de "
             "acontecimientos (en lo sucesivo, «archivos de registro») a lo largo de todo el ciclo de vida del sistema."),
        "Igual que en uso civil; el responsable del despliegue conserva los registros al menos seis meses (art. 26.6).",
        "no", "No existe. Y es justo lo que haría falta: España declaró al ratificar el Protocolo que las decisiones "
              "de los mandos se juzgan según la información disponible en ese momento, y la responsabilidad de los "
              "superiores depende de lo que sabían. Sin registros no se puede reconstruir qué información dio la IA.",
        [PA1_DECL_INFORMACION, PA1_86_2],
    ),
    Obligacion(
        "transparencia", "Mientras funciona", "Transparencia e instrucciones de uso",
        "Quien usa el sistema debe poder entender sus resultados y conocer sus limitaciones.",
        cita("RIA", "art. 13.1", "funcionan con un nivel de transparencia suficiente para que los responsables del "
             "despliegue interpreten y usen correctamente sus resultados de salida"),
        "Igual que en uso civil.",
        "no", "No existe. El Convenio del Consejo de Europa sí exige transparencia (art. 8), pero excluye la "
              "defensa nacional (art. 3.4).",
        [CCE_8],
    ),
    Obligacion(
        "supervision_humana", "Mientras funciona", "Supervisión humana",
        "Una persona debe poder vigilar el sistema, entender sus límites, no fiarse ciegamente y detenerlo.",
        cita("RIA", "art. 14.1", "puedan ser vigilados de manera efectiva por personas físicas durante el período que "
             "estén en uso"),
        "Reforzada en la identificación biométrica: ninguna decisión sin que dos personas confirmen por separado la "
        "identificación (art. 14.5).",
        "indirecto", "El Derecho humanitario obliga a las personas que preparan o deciden un ataque a verificar el "
                     "objetivo y a suspenderlo si no es militar. Pero no exige que los sistemas se diseñen para "
                     "permitir esa supervisión, ni regula el «sesgo de automatización».",
        [PA1_57, PA1_57_2_B],
    ),
    Obligacion(
        "precision", "Mientras funciona", "Precisión, solidez y ciberseguridad",
        "El sistema debe acertar lo suficiente, resistir errores y ataques informáticos, y declarar su precisión.",
        cita("RIA", "art. 15.1", "alcancen un nivel adecuado de precisión, solidez y ciberseguridad y funcionen de manera "
             "uniforme en esos sentidos durante todo su ciclo de vida"),
        "Igual que en uso civil.",
        "indirecto", "No hay estándar de precisión. Solo la prohibición general de medios que no pueden dirigirse "
                     "contra un objetivo militar concreto.",
        [PA1_51_4],
    ),
    # --- Si algo falla --------------------------------------------------------------------------
    Obligacion(
        "vigilancia_post", "Si algo falla", "Seguimiento después de comercializarlo",
        "El proveedor debe seguir recogiendo datos de cómo funciona el sistema en la práctica.",
        cita("RIA", "art. 72.1", "Los proveedores establecerán y documentarán un sistema de vigilancia "
             "poscomercialización"),
        "Igual que en uso civil.",
        "no", "No existe.",
    ),
    Obligacion(
        "incidentes", "Si algo falla", "Notificación de incidentes graves",
        "Si el sistema causa una muerte, un daño grave o vulnera derechos fundamentales, hay que comunicarlo a la "
        "autoridad.",
        cita("RIA", "art. 73.1", "notificarán cualquier incidente grave a las autoridades de vigilancia del mercado de "
             "los Estados miembros en los que se haya producido dicho incidente"),
        "Igual que en uso civil.",
        "no", "No hay notificación de fallos del sistema. Los jefes militares deben impedir y denunciar las "
              "infracciones de sus subordinados, pero eso se refiere a personas, no a errores de una máquina.",
        [PA1_87_1],
    ),
    Obligacion(
        "autoridad", "Si algo falla", "Control por una autoridad de vigilancia",
        "Una autoridad pública puede inspeccionar el sistema, pedir información y retirarlo del mercado.",
        cita("RIA", "art. 74.1", "El Reglamento (UE) 2019/1020 se aplicará a los sistemas de IA regulados por el presente "
             "Reglamento."),
        "Igual que en uso civil, con autoridades específicas para los usos policiales.",
        "no", "No hay ninguna autoridad independiente que supervise los sistemas de IA militares. El art. 82 prevé "
              "asesores jurídicos para los comandantes, pero asesoran, no supervisan.",
        [PA1_82],
    ),
    Obligacion(
        "sanciones", "Si algo falla", "Multas por incumplir",
        "Incumplir las prohibiciones puede costar hasta 35 millones de euros o el 7 % de la facturación mundial.",
        cita("RIA", "art. 99.3", "estará sujeto a multas administrativas de hasta 35 000 000 EUR"),
        "Igual que en uso civil.",
        "indirecto", "No hay sanciones por cómo se diseña o usa un sistema de IA. Sí hay responsabilidad penal "
                     "individual por las infracciones graves del Derecho humanitario, como atacar a civiles "
                     "intencionadamente.",
        [PA1_85_3],
    ),
    # --- Derechos de las personas afectadas -----------------------------------------------------
    Obligacion(
        "reclamacion", "Derechos de las personas", "Derecho a reclamar",
        "Cualquiera que crea que se ha infringido el Reglamento puede reclamar ante la autoridad.",
        cita("RIA", "art. 85", "toda persona física o jurídica que tenga motivos para considerar que se ha infringido lo "
             "dispuesto en el presente Reglamento podrá presentar reclamaciones ante la autoridad de vigilancia del "
             "mercado pertinente"),
        "Igual que en uso civil.",
        "no", "No existe una vía de reclamación sobre el sistema.",
    ),
    Obligacion(
        "explicacion", "Derechos de las personas", "Derecho a una explicación",
        "Quien se vea perjudicado por una decisión basada en el sistema puede pedir que le expliquen el papel de la IA.",
        cita("RIA", "art. 86.1", "tendrá derecho a obtener del responsable del despliegue explicaciones claras y "
             "significativas acerca del papel que el sistema de IA ha tenido en el proceso de toma de decisiones"),
        "Igual que en uso civil.",
        "no", "No existe.",
    ),
]
OBLIGACIONES_POR_ID = {o.id: o for o in OBLIGACIONES}
GRUPOS = list(dict.fromkeys(o.grupo for o in OBLIGACIONES))


@dataclass
class NormaDIH:
    nombre: str
    explicacion: str
    cita: Cita


# Lo que sí se aplica en uso militar: principios generales del Derecho Internacional Humanitario
LO_QUE_QUEDA = [
    NormaDIH("Los medios de guerra no son ilimitados",
              "Punto de partida del Derecho humanitario: no todo vale para combatir.", PA1_35_1),
    NormaDIH("Revisión jurídica de armas nuevas",
              "Antes de adoptar un arma o «medio o método de guerra» nuevo, el Estado debe comprobar si es legal. Es "
              "la vía natural para exigir requisitos a la IA militar, pero el Protocolo no dice cómo hacerla.", PA1_36),
    NormaDIH("Principio de distinción",
              "Hay que distinguir siempre entre civiles y combatientes. Un sistema que clasifica personas en imágenes "
              "afecta de lleno a este principio.", PA1_48),
    NormaDIH("Prohibición de ataques indiscriminados",
              "Prohibidos los medios que no pueden dirigirse contra un objetivo militar concreto.", PA1_51_4),
    NormaDIH("Proporcionalidad",
              "Prohibido el ataque cuyo daño civil previsto sea excesivo frente a la ventaja militar.", PA1_51_5),
    NormaDIH("Precauciones en el ataque",
              "Quien prepara o decide un ataque debe hacer todo lo factible para verificar que el objetivo es "
              "militar, y suspenderlo si no lo es. Es lo más parecido a la «supervisión humana».", PA1_57),
    NormaDIH("Asesores jurídicos",
              "Los comandantes deben contar con asesores jurídicos: una puerta para que juristas revisen el uso de IA.",
              PA1_82),
    NormaDIH("Responsabilidad de los superiores",
              "Los superiores responden si sabían o tenían información para saber que se iba a cometer una infracción.",
              PA1_86_2),
    NormaDIH("Declaración de España: solo armas convencionales",
              "Al ratificar el Protocolo, España declaró que se aplica exclusivamente a las armas convencionales.",
              PA1_DECL_CONVENCIONALES),
    NormaDIH("Declaración de España: información disponible",
              "España declaró que las decisiones de los mandos solo pueden basarse en la información disponible en "
              "ese momento. Si esa información la produce una IA, su fiabilidad pasa a ser una cuestión jurídica.",
              PA1_DECL_INFORMACION),
]

# El Convenio del Consejo de Europa tiene obligaciones parecidas, pero no para la defensa
CONVENIO_EXCLUYE = [CCE_16_1, CCE_8]

TODAS_LAS_CITAS = (
    [o.cita for o in OBLIGACIONES] + [c for o in OBLIGACIONES for c in o.citas_militar]
    + [n.cita for n in LO_QUE_QUEDA] + CONVENIO_EXCLUYE
)
