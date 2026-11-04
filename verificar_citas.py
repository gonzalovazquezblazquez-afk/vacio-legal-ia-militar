"""Comprueba todas las citas legales del proyecto contra el texto oficial.

    .venv/bin/python verificar_citas.py

Revisa las citas del navegador, del comparador y de los informes de ejemplo, y que los casos de
ejemplo den el resultado esperado. Termina con error si algo falla, para ejecutarlo antes de cada commit.
"""

import sys

import empresas
import obligaciones
import regimen
from casos import CASOS_POR_ID
from informe_ia import cargar_ejemplos, comprobar
from normas import Cita, verificar

# Resultado que debe dar el navegador en cada caso: «mismo sistema, tres usos, tres leyes»
ESPERADO = {"salvamento": "alto_riesgo", "policia": "prohibido", "ejercito": "fuera", "dual": "alto_riesgo"}


def revisar(nombre: str, citas: list[Cita]) -> int:
    fallos = 0
    for c in citas:
        v = verificar(c)
        if not v.ok:
            fallos += 1
            print(f"  ❌ {c.referencia}: {v.mensaje}\n     «{c.texto[:100]}»")
        elif v.aviso_omnibus:
            print(f"  ℹ️  {c.referencia}: Ómnibus 2026/1744 — {v.aviso_omnibus}")
    print(f"{'✅' if not fallos else '❌'} {nombre}: {len(citas) - fallos}/{len(citas)} citas verificadas")
    return fallos


if __name__ == "__main__":
    fallos = revisar("Navegador del régimen jurídico", regimen.TODAS_LAS_CITAS)
    fallos += revisar("Comparador «lo que desaparece»", obligaciones.TODAS_LAS_CITAS)
    fallos += revisar("Empresas, Estados y riesgos", empresas.TODAS_LAS_CITAS)
    for clave, informe in cargar_ejemplos().items():
        fallos += revisar(f"Informe de ejemplo «{clave}»", [c.cita for c in informe.citas])
        comprobacion = comprobar(informe)
        if not comprobacion.clasificacion_coincide:
            fallos += 1
            print(f"  ❌ La clasificación del informe ({informe.clasificacion_civil}) no coincide con la del "
                  f"navegador ({comprobacion.regimen_civil.categoria})")
    for clave, esperado in ESPERADO.items():
        obtenido = regimen.navegar(CASOS_POR_ID[clave].hechos).categoria
        if obtenido != esperado:
            fallos += 1
            print(f"❌ Caso «{clave}»: el navegador da «{obtenido}» y se esperaba «{esperado}»")
    print("✅ Casos de ejemplo: resultados del navegador correctos" if not fallos else f"\n❌ {fallos} fallos")
    sys.exit(1 if fallos else 0)
