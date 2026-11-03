"""Casos de ejemplo: la misma tecnología ficticia (VIGÍA, detección de personas y vehículos en imágenes
de dron) usada para cuatro fines distintos. Todos los sistemas y organismos son inventados.
"""

from dataclasses import dataclass

from regimen import Hechos


@dataclass
class Caso:
    id: str
    titulo: str
    icono: str
    uso: str
    descripcion: str  # lo que se le da a la IA para el «informe del vacío»
    hechos: Hechos  # lo que contestaría una persona en el navegador


TECNOLOGIA = ("VIGÍA es un sistema ficticio de visión artificial que analiza el vídeo de drones y marca en pantalla "
              "las personas y los vehículos que detecta, con un porcentaje de confianza.")

CASOS = [
    Caso(
        "salvamento", "Salvamento marítimo", "🛟", "Civil",
        "Un servicio público de salvamento marítimo (ficticio) usa VIGÍA en drones que sobrevuelan el mar tras un "
        "naufragio. El sistema detecta personas en el agua y embarcaciones pequeñas, las ordena por urgencia según "
        "su posición y la deriva estimada, y propone al centro de coordinación qué unidad de rescate enviar primero "
        "y a qué punto. El coordinador de guardia ve la propuesta en pantalla y decide el envío. El sistema no "
        "identifica a las personas: solo detecta que hay alguien.",
        Hechos(fines=["civil"], identificacion_biometrica=False, tiempo_real=False, espacio_publico=True,
               excepcion_policial="ninguna", emergencias=True, policial_anexo_iii_6=False, tarea_preparatoria=False),
    ),
    Caso(
        "policia", "Vigilancia policial", "🚓", "Policial",
        "Una policía (ficticia) usa VIGÍA en drones durante una manifestación en el centro de una ciudad. Además "
        "de detectar personas y vehículos, el sistema recorta las caras de los asistentes y las compara al momento "
        "con una base de datos de personas con antecedentes policiales, avisando a los agentes cuando encuentra una "
        "coincidencia. No se limita a buscar a una persona concreta ni hay una autorización judicial previa.",
        Hechos(fines=["policial"], identificacion_biometrica=True, tiempo_real=True, espacio_publico=True,
               excepcion_policial="ninguna", emergencias=False, policial_anexo_iii_6=False, tarea_preparatoria=False),
    ),
    Caso(
        "ejercito", "Uso militar", "🪖", "Militar",
        "Las fuerzas armadas de un Estado (ficticio) usan VIGÍA, sin cambios técnicos, durante un conflicto armado "
        "internacional. Los drones de reconocimiento sobrevuelan una zona donde hay a la vez civiles y combatientes; "
        "el sistema marca las personas y los vehículos detectados y los muestra a analistas de inteligencia, que "
        "elaboran informes para los mandos. VIGÍA no controla ningún arma ni decide nada por sí mismo, pero sus "
        "detecciones pueden acabar influyendo en decisiones militares.",
        Hechos(fines=["militar"], identificacion_biometrica=False, tiempo_real=False, espacio_publico=True,
               excepcion_policial="ninguna", emergencias=False, policial_anexo_iii_6=False, tarea_preparatoria=False),
    ),
    Caso(
        "dual", "Uso dual", "🔀", "Civil + militar",
        "La empresa (ficticia) que fabrica VIGÍA vende la misma versión del sistema a la vez al servicio de "
        "salvamento marítimo, para priorizar rescates, y al ejército, para reconocimiento.",
        Hechos(fines=["civil", "militar"], identificacion_biometrica=False, tiempo_real=False, espacio_publico=True,
               excepcion_policial="ninguna", emergencias=True, policial_anexo_iii_6=False, tarea_preparatoria=False),
    ),
]
CASOS_POR_ID = {c.id: c for c in CASOS}
# Los tres usos del mensaje del proyecto: «mismo sistema, tres usos, tres leyes»
TRES_USOS = [CASOS_POR_ID[i] for i in ("salvamento", "policia", "ejercito")]
