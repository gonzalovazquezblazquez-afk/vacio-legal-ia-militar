"""Interfaz web del proyecto. Se arranca con:
    .venv/bin/streamlit run app.py
"""

import os
from datetime import date

import pandas as pd
import streamlit as st

from casos import CASOS, CASOS_POR_ID, TECNOLOGIA, TRES_USOS
from informe import generar_informe
from informe_ia import (LONGITUD_MAXIMA, ErrorAnalisis, InformeVacio, cargar_ejemplos, comprobar,
                        generar_informe_vacio)
from normas import NORMAS, Cita, verificar
from obligaciones import (CONVENIO_EXCLUYE, ESTADOS_MILITAR, GRUPOS, LO_QUE_QUEDA, OBLIGACIONES,
                          OBLIGACIONES_POR_ID)
import empresas
import obligaciones
import regimen
from empresas import (ACTORES, ACTORES_POR_ID, CITAS_CIVIL, CONCLUSION_ESCENARIO, CONTEXTO_SECTOR, ESCENARIO, PELIGROS,
                      PELIGROS_POR_ID, REACCIONES,
                      RESPUESTAS)
from regimen import CCE_3_4, EXCEPCIONES, NOMBRES_FINES, Hechos, Resultado, con_fines, navegar

REPOSITORIO = "https://github.com/gonzalovazquezblazquez-afk/vacio-legal-ia-militar"
ICONO_CATEGORIA = {"fuera": "⚪", "prohibido": "⛔", "excepcion_autorizada": "🟠", "alto_riesgo": "🟠",
                   "posible_excepcion_6_3": "🟡", "minimo": "🟢"}
CAJA_CATEGORIA = {"fuera": st.info, "prohibido": st.error, "excepcion_autorizada": st.warning,
                  "alto_riesgo": st.warning, "posible_excepcion_6_3": st.warning, "minimo": st.success}
ICONO_RESPUESTA = {"si": "✅", "solo_dolo": "⚠️", "indirecto": "〰️", "no": "❌"}
ICONO_MILITAR = {"no": "❌", "indirecto": "〰️", "parcial": "🟡"}
GRAVEDAD = {"alta": "🔴 Alta", "media": "🟡 Media", "baja": "🔵 Baja"}
CAJA_GRAVEDAD = {"alta": st.error, "media": st.warning, "baja": st.info}
RESUMEN_CATEGORIA = {
    "alto_riesgo": "Anexo III, punto 5.d): gestión de riesgos, registros, supervisión humana y más",
    "prohibido": "Art. 5.1.h): identificación biométrica remota en tiempo real en la calle",
    "fuera": "Solo los principios generales del Derecho Internacional Humanitario",
}
PRINCIPIOS = {"distincion": "distinción", "proporcionalidad": "proporcionalidad", "precauciones": "precauciones",
              "responsabilidad": "responsabilidad", "otro": "otro"}

st.set_page_config(page_title="El vacío legal de la IA militar", page_icon="⚖️", layout="wide")


def mostrar_cita(c: Cita, comentario: str = ""):
    v = verificar(c)
    st.markdown(f"**{c.referencia}**" + (f" · {comentario}" if comentario else ""))
    st.markdown(f"> «{c.texto}»")
    st.caption(("✅ " if v.ok else "❌ ") + v.mensaje)
    if v.aviso_omnibus:
        st.caption(f"ℹ️ Modificado por el Ómnibus digital sobre IA (Reglamento (UE) 2026/1744): {v.aviso_omnibus}.")


def mostrar_citas(citas: list[Cita], titulo: str = "Fundamentos"):
    verificadas = sum(verificar(c).ok for c in citas)
    with st.expander(f"📜 {titulo}: {verificadas}/{len(citas)} citas comprobadas en el texto oficial"):
        for c in citas:
            mostrar_cita(c)


def mostrar_regimen(resultado: Resultado):
    CAJA_CATEGORIA[resultado.categoria](f"**{ICONO_CATEGORIA[resultado.categoria]} {resultado.titular}**")
    for i, paso in enumerate(resultado.pasos, 1):
        st.markdown(f"**{i}. {paso.pregunta}**  \n{paso.respuesta}")
        st.caption(paso.explicacion)
        mostrar_citas(paso.citas)


# --- Cabecera ------------------------------------------------------------------------------

st.title("⚖️ El vacío legal de la IA militar")
st.markdown("### Mismo sistema, tres usos, tres leyes")
st.write(
    "El Reglamento europeo de IA no se aplica a los sistemas usados **exclusivamente con fines militares, de "
    "defensa o de seguridad nacional** (art. 2.3). Su considerando 24 remite al Derecho Internacional Público como "
    "«marco jurídico más adecuado», pero el Derecho Internacional Humanitario **no tiene obligaciones específicas "
    "sobre IA**. Resultado: la misma tecnología pasa de tener una veintena de obligaciones a tener solo principios "
    "generales."
)
st.caption(TECNOLOGIA)
columnas = st.columns(3)
for columna, caso in zip(columnas, TRES_USOS):
    resultado = navegar(caso.hechos)
    with columna.container(border=True):
        st.markdown(f"#### {caso.icono} {caso.titulo}")
        st.caption(f"Uso {caso.uso.lower()}")
        st.markdown(f"**{ICONO_CATEGORIA[resultado.categoria]} {resultado.titular}**")
        st.caption(RESUMEN_CATEGORIA.get(resultado.categoria, ""))

st.warning(
    "**Herramienta de aprendizaje y apoyo al análisis jurídico, no un dictamen.** Solo analiza sistemas ficticios "
    "descritos de forma general. No ayuda a diseñar armas ni a elegir objetivos.",
    icon="⚖️",
)

tab_navegador, tab_comparador, tab_empresas, tab_informe, tab_fuentes = st.tabs(
    ["🧭 Navegador del régimen jurídico", "⚖️ Lo que desaparece", "🏢 Empresas, Estados y riesgos",
     "🤖 Informe del vacío", "📚 Fuentes y límites"])

# --- 1. Navegador ------------------------------------------------------------------------------

CAMPOS = ["fines", "identificacion_biometrica", "tiempo_real", "espacio_publico", "excepcion_policial",
          "emergencias", "policial_anexo_iii_6", "tarea_preparatoria"]
if "nav_fines" not in st.session_state:
    for campo, valor in CASOS_POR_ID["salvamento"].hechos.model_dump().items():
        st.session_state[f"nav_{campo}"] = valor


def cargar_caso():
    caso = CASOS_POR_ID[st.session_state["nav_caso"]]
    for campo, valor in caso.hechos.model_dump().items():
        st.session_state[f"nav_{campo}"] = valor


with tab_navegador:
    st.write("Describe el sistema y su uso, y el navegador recorre el árbol de decisión del Reglamento de IA. "
             "**Aquí no interviene ninguna IA:** son reglas escritas en código, con el artículo que justifica cada "
             "paso.")
    st.selectbox("Cargar un caso de ejemplo", [c.id for c in CASOS], key="nav_caso", on_change=cargar_caso,
                 format_func=lambda i: f"{CASOS_POR_ID[i].icono} {CASOS_POR_ID[i].titulo}")
    st.caption(CASOS_POR_ID[st.session_state["nav_caso"]].descripcion)

    izquierda, derecha = st.columns([2, 3], gap="large")
    with izquierda:
        st.multiselect("¿Para qué se introduce en el mercado o se usa?", list(NOMBRES_FINES),
                       format_func=NOMBRES_FINES.get, key="nav_fines",
                       help="Si marcas el fin militar y otro más, es un sistema de uso dual.")
        st.checkbox("Identifica a personas (biometría)", key="nav_identificacion_biometrica",
                    help="Identifica a personas concretas comparando sus datos biométricos (p. ej., la cara) con una "
                         "base de datos. Detectar que hay «una persona» no es identificarla (art. 3, punto 41).")
        if st.session_state["nav_identificacion_biometrica"]:
            st.checkbox("Identificación en tiempo real", key="nav_tiempo_real",
                        help="La recogida, la comparación y la identificación se producen sin demora significativa.")
        st.checkbox("Espacios de acceso público", key="nav_espacio_publico",
                    help="Lugares a los que puede acceder cualquiera: calles, plazas, playas, el mar…")
        if (st.session_state["nav_identificacion_biometrica"] and st.session_state["nav_tiempo_real"]
                and "policial" in st.session_state["nav_fines"]):
            st.selectbox("Objetivo concreto del uso policial", list(EXCEPCIONES), format_func=EXCEPCIONES.get,
                         key="nav_excepcion_policial")
        st.checkbox("Envía o prioriza servicios de emergencia", key="nav_emergencias",
                    help="Decide o propone a qué emergencia se envía primero el rescate, los bomberos o los sanitarios "
                         "(anexo III, punto 5.d).")
        if "policial" in st.session_state["nav_fines"]:
            st.checkbox("Valora pruebas, riesgos de delito o perfiles", key="nav_policial_anexo_iii_6",
                        help="La policía lo usa para valorar la fiabilidad de pruebas, el riesgo de que alguien cometa "
                             "un delito o sea víctima, o para elaborar perfiles (anexo III, punto 6).")
        st.checkbox("Solo prepara la decisión humana", key="nav_tarea_preparatoria",
                    help="Solo hace una tarea preparatoria o de procedimiento limitada y no influye sustancialmente "
                         "en la decisión (posible excepción del art. 6.3).")

    with derecha:
        if not st.session_state["nav_fines"]:
            st.info("Marca al menos un fin.")
        else:
            hechos = Hechos(**{campo: st.session_state.get(f"nav_{campo}", False if campo != "excepcion_policial"
                                                             else "ninguna") for campo in CAMPOS})
            if not hechos.identificacion_biometrica:
                hechos = hechos.model_copy(update={"tiempo_real": False, "excepcion_policial": "ninguna"})
            mostrar_regimen(navegar(hechos))

            st.markdown("##### ¿Y si el mismo sistema se usara para otra cosa?")
            filas = []
            for fines in (["civil"], ["policial"], ["militar"], ["civil", "militar"]):
                otro = navegar(con_fines(hechos, fines))
                filas.append({"Uso": " + ".join(NOMBRES_FINES[f].split(" (")[0] for f in fines),
                              "Resultado": f"{ICONO_CATEGORIA[otro.categoria]} {otro.titular}"})
            st.dataframe(pd.DataFrame(filas), hide_index=True, width="stretch")

# --- 2. Comparador -----------------------------------------------------------------------------

with tab_comparador:
    st.write("Las obligaciones de un sistema de IA de **alto riesgo** y qué queda de cada una cuando el mismo "
             "sistema se usa **exclusivamente con fines militares**. Cada artículo se ha comprobado en el texto "
             "oficial.")
    recuento = {estado: sum(o.militar == estado for o in OBLIGACIONES) for estado in ESTADOS_MILITAR}
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Obligaciones en uso civil", len(OBLIGACIONES))
    c2.metric("❌ No existen en uso militar", recuento["no"])
    c3.metric("〰️ Solo indirectamente", recuento["indirecto"])
    c4.metric("🟡 Parcialmente", recuento["parcial"])

    filas = [{
        "Obligación": o.nombre,
        "Artículo": o.articulo_corto,
        "Militar exclusivo": f"{ICONO_MILITAR[o.militar]} {ESTADOS_MILITAR[o.militar]}",
        "Civil": "✅ Sí",
        "Policial": "✅ Sí" if o.policial.startswith("Igual") else "✅ Sí, con matices",
        "Cuándo": o.grupo,
    } for o in OBLIGACIONES]
    st.dataframe(pd.DataFrame(filas), hide_index=True, width="stretch", height=740)

    st.markdown("#### Obligación por obligación")
    for grupo in GRUPOS:
        st.markdown(f"**{grupo}**")
        for o in (o for o in OBLIGACIONES if o.grupo == grupo):
            with st.expander(f"{ICONO_MILITAR[o.militar]} {o.nombre} · {o.cita.referencia}"):
                st.write(o.que_exige)
                mostrar_cita(o.cita)
                st.markdown(f"**En uso policial:** {o.policial}")
                st.markdown(f"**En uso militar — {ESTADOS_MILITAR[o.militar].lower()}:** {o.militar_explicacion}")
                for c in o.citas_militar:
                    mostrar_cita(c)

    st.markdown("#### Lo que sí queda en uso militar")
    st.write("Principios generales del Derecho Internacional Humanitario (Protocolo Adicional I a los Convenios de "
             "Ginebra, ratificado por España en 1989). Obligan a los Estados y a las personas que deciden, pero no "
             "dicen nada específico sobre cómo deben diseñarse o controlarse los sistemas de IA.")
    for norma in LO_QUE_QUEDA:
        with st.expander(f"{norma.nombre} · {norma.cita.referencia}"):
            st.write(norma.explicacion)
            mostrar_cita(norma.cita)
    st.markdown("#### ¿Y el Convenio Marco del Consejo de Europa sobre IA?")
    st.write("Es el primer tratado internacional vinculante sobre IA y tiene obligaciones parecidas (gestión de "
             "riesgos, transparencia y supervisión), pero excluye la defensa nacional:")
    for c in [CCE_3_4] + CONVENIO_EXCLUYE:
        mostrar_cita(c)

# --- 3. Informe del vacío ----------------------------------------------------------------------


@st.cache_resource
def informes_de_ejemplo() -> dict[str, InformeVacio]:
    return cargar_ejemplos()


def mostrar_informe(informe: InformeVacio):
    comprobacion = comprobar(informe)
    validacion = st.session_state.get("validacion")
    if validacion:
        st.success(f"✅ Validado por **{validacion['nombre']}** el {validacion['fecha']}.")
    else:
        st.warning("📝 **Borrador:** nadie ha validado todavía este informe. Revísalo y valídalo al final.")
    st.download_button(
        "📥 Descargar informe en PDF",
        data=generar_informe(informe, st.session_state["titulo"], validacion, st.session_state["es_ejemplo"]),
        file_name="informe_vacio_legal.pdf", mime="application/pdf", type="primary")

    st.markdown("#### El sistema")
    st.write(informe.resumen_sistema)

    st.markdown("#### Qué ley se aplica (calculado por el código)")
    col_uso, col_civil = st.columns(2, gap="large")
    with col_uso:
        st.markdown("**Uso descrito**")
        mostrar_regimen(comprobacion.regimen_uso)
    with col_civil:
        st.markdown(f"**Uso civil o policial equivalente:** {informe.uso_civil_equivalente}")
        mostrar_regimen(comprobacion.regimen_civil)
    if comprobacion.clasificacion_coincide:
        st.caption("✅ La clasificación que propone la IA coincide con la que calcula el código.")
    else:
        st.error(f"⚠️ La IA proponía «{regimen.CATEGORIAS[informe.clasificacion_civil]}», pero el código "
                 f"calcula «{comprobacion.regimen_civil.titular}». Revisa los hechos.")
    st.write(informe.explicacion_clasificacion)

    st.markdown("#### Lo que desaparece en uso militar")
    st.dataframe(pd.DataFrame([{
        "Obligación": OBLIGACIONES_POR_ID[p.obligacion].nombre,
        "Artículo": OBLIGACIONES_POR_ID[p.obligacion].articulo_corto,
        "En uso militar": f"{ICONO_MILITAR[OBLIGACIONES_POR_ID[p.obligacion].militar]} "
                          f"{ESTADOS_MILITAR[OBLIGACIONES_POR_ID[p.obligacion].militar]}",
        "Qué supone para este sistema": p.consecuencia,
    } for p in informe.obligaciones_perdidas]), hide_index=True, width="stretch")

    st.markdown("#### Riesgos que quedan sin cubrir")
    for r in informe.riesgos_sin_cubrir:
        CAJA_GRAVEDAD[r.gravedad](f"**{GRAVEDAD[r.gravedad]} · {r.riesgo}** (principio: "
                                  f"{PRINCIPIOS[r.principio_afectado]})\n\n{r.explicacion}")

    st.markdown("#### Requisitos que podrían adoptarse voluntariamente")
    for i, req in enumerate(informe.requisitos_voluntarios, 1):
        obligacion = OBLIGACIONES_POR_ID[req.inspirado_en]
        st.markdown(f"**{i}. {req.requisito}**  \nInspirado en: *{obligacion.nombre}* "
                    f"({obligacion.cita.referencia}). Vía: {req.como_adoptarlo}.")

    if informe.responsabilidad_si_falla:
        st.markdown("#### Quién respondería si el sistema causara daños a civiles")
        st.dataframe(pd.DataFrame([{
            "Quién": ACTORES_POR_ID[r.actor].nombre,
            "En general": f"{ICONO_RESPUESTA[ACTORES_POR_ID[r.actor].militar]} "
                          f"{RESPUESTAS[ACTORES_POR_ID[r.actor].militar]}",
            "En este caso": r.consecuencia,
        } for r in informe.responsabilidad_si_falla]), hide_index=True, width="stretch")

    col_empresa, col_estados = st.columns(2, gap="large")
    with col_empresa:
        st.markdown("#### 🏢 Cómo respondería la empresa")
        for punto in informe.respuesta_empresa:
            st.markdown(f"- {punto}")
    with col_estados:
        st.markdown("#### 🏛️ Cómo responderían los Estados")
        for punto in informe.respuesta_estados:
            st.markdown(f"- {punto}")

    if informe.peligros_internacionales:
        st.markdown("#### Peligros para la comunidad internacional")
        for d in informe.peligros_internacionales:
            peligro = PELIGROS_POR_ID[d.peligro]
            CAJA_GRAVEDAD[peligro.gravedad](f"**{GRAVEDAD[peligro.gravedad]} · {peligro.nombre}**\n\n"
                                            f"{d.como_se_manifiesta}")

    st.markdown(f"#### Fundamentos: {comprobacion.citas_verificadas}/{comprobacion.citas_total} citas "
                "comprobadas en el texto oficial")
    for c in informe.citas:
        mostrar_cita(c.cita, c.para_que)

    if informe.dudas_para_revision:
        st.markdown("#### Puntos para la revisión humana")
        for duda in informe.dudas_para_revision:
            st.markdown(f"- {duda}")

    st.markdown("#### Validación humana")
    with st.form("formulario_validacion"):
        nombre = st.text_input("Nombre de quien revisa el informe")
        revisado = st.checkbox("He revisado la clasificación, las citas y las conclusiones")
        if st.form_submit_button("Validar informe"):
            if nombre.strip() and revisado:
                st.session_state["validacion"] = {"nombre": nombre.strip(), "fecha": f"{date.today():%d/%m/%Y}"}
                st.rerun()
            st.error("Escribe tu nombre y confirma que has revisado el informe.")


with tab_informe:
    st.write("La IA (API de Claude) analiza la descripción de un sistema **ficticio** y prepara el informe del "
             "vacío: cómo se clasificaría en uso civil, qué obligaciones pierde en uso militar, qué riesgos quedan "
             "sin cubrir y qué requisitos podrían adoptarse voluntariamente. **La IA propone; el código comprueba "
             "y una persona decide:** la clasificación la calcula el navegador, cada cita se verifica en el texto "
             "oficial y el informe queda como borrador hasta que alguien lo valida.")
    if os.getenv("ANTHROPIC_API_KEY"):
        descripcion = st.text_area(
            "Descripción del sistema ficticio", height=180, max_chars=LONGITUD_MAXIMA,
            placeholder="Qué hace el sistema, quién lo usa, para qué y quién toma las decisiones. Solo sistemas "
                        "ficticios y descritos de forma general.")
        if st.button("Generar informe", type="primary", disabled=not descripcion.strip()):
            with st.spinner("Analizando el sistema y verificando las citas…"):
                try:
                    st.session_state.update(informe=generar_informe_vacio(descripcion), titulo="Sistema descrito",
                                            descripcion=descripcion, es_ejemplo=False, validacion=None)
                except ErrorAnalisis as e:
                    st.error(str(e))
    else:
        st.info("**Modo demo.** Sin clave de la API se muestran informes de ejemplo **preparados de antemano** (no "
                "generados en directo) para los tres usos de VIGÍA. Para analizar tus propios sistemas ficticios, "
                f"instala la aplicación con tu clave siguiendo el [repositorio]({REPOSITORIO}).", icon="🧪")

    ejemplos = informes_de_ejemplo()
    elegido = st.selectbox("Informe de ejemplo", list(ejemplos),
                           format_func=lambda i: f"{CASOS_POR_ID[i].icono} {CASOS_POR_ID[i].titulo}",
                           index=list(ejemplos).index("ejercito"))
    if st.button("Ver informe de ejemplo"):
        st.session_state.update(informe=ejemplos[elegido], titulo=CASOS_POR_ID[elegido].titulo,
                                descripcion=CASOS_POR_ID[elegido].descripcion, es_ejemplo=True, validacion=None)

    informe: InformeVacio | None = st.session_state.get("informe")
    if informe is not None:
        st.divider()
        st.subheader(f"Informe del vacío: {st.session_state['titulo']}"
                     + (" (ejemplo preparado de antemano)" if st.session_state["es_ejemplo"] else ""))
        st.caption(f"Descripción analizada: {st.session_state['descripcion']}")
        if informe.fuera_de_alcance:
            st.error(f"**Fuera del alcance de esta herramienta.** {informe.motivo_fuera_de_alcance}")
        else:
            mostrar_informe(informe)

# --- Empresas, Estados y riesgos ---------------------------------------------------------------

with tab_empresas:
    st.write("Hasta aquí, el vacío visto desde la ley. Aquí, visto desde quienes actúan dentro de él: **las "
             "empresas que desarrollan IA militar y los Estados que la usan**. La empresa del escenario es "
             "ficticia; las reales aparecen al final solo como contexto.")

    st.markdown("#### 1. El escenario: la máquina se equivoca")
    st.info(ESCENARIO, icon="🚌")

    st.markdown("#### 2. ¿Quién responde?")
    st.dataframe(pd.DataFrame([{
        "Quién": a.nombre,
        "En uso militar": f"{ICONO_RESPUESTA[a.militar]} {RESPUESTAS[a.militar]}",
        "Si el mismo error ocurriera en salvamento (uso civil)": a.civil,
    } for a in ACTORES]), hide_index=True, width="stretch")
    for a in ACTORES:
        with st.expander(f"{ICONO_RESPUESTA[a.militar]} {a.nombre}: {RESPUESTAS[a.militar].lower()}"):
            st.write(a.explicacion)
            for c in a.citas:
                mostrar_cita(c)
    st.warning(CONCLUSION_ESCENARIO, icon="⚖️")
    mostrar_citas(CITAS_CIVIL, "Lo que se activaría en uso civil")

    st.markdown("#### 3. Cómo responderían la empresa y los Estados")
    col_empresa, col_estados = st.columns(2, gap="large")
    for columna, quien, titulo in ((col_empresa, "empresa", "🏢 La empresa"), (col_estados, "estados", "🏛️ Los Estados")):
        with columna:
            st.markdown(f"**{titulo}**")
            for r in (r for r in REACCIONES if r.quien == quien):
                st.markdown(f"**{r.titulo}.** {r.explicacion}")
                if r.citas:
                    mostrar_citas(r.citas)

    st.markdown("#### 4. El peligro para la comunidad internacional")
    st.caption("Análisis propio a partir de las normas citadas: son riesgos, no hechos comprobados.")
    for p in PELIGROS:
        CAJA_GRAVEDAD[p.gravedad](f"**{GRAVEDAD[p.gravedad]} · {p.nombre}**\n\n{p.explicacion}")
        mostrar_citas(p.citas)

    st.markdown("#### Contexto real del sector")
    st.caption("Hechos públicos para situar el análisis. No se atribuye ninguna responsabilidad a estas empresas.")
    for nombre, texto, url in CONTEXTO_SECTOR:
        st.markdown(f"- **{nombre}.** {texto} ([fuente]({url}))")

# --- 4. Fuentes y límites ----------------------------------------------------------------------

with tab_fuentes:
    todas = regimen.TODAS_LAS_CITAS + obligaciones.TODAS_LAS_CITAS + empresas.TODAS_LAS_CITAS + [
        c.cita for informe in informes_de_ejemplo().values() for c in informe.citas]
    verificadas = sum(verificar(c).ok for c in todas)
    st.metric("Citas del proyecto comprobadas palabra por palabra", f"{verificadas}/{len(todas)}")
    st.markdown("#### Textos oficiales")
    for norma in NORMAS.values():
        st.markdown(f"- **[{norma['nombre']}]({norma['url']})**  \n{norma['publicacion']}. "
                    f"Descargado el {norma['descargado']}.")
    st.markdown(
        "#### Cómo se verifican las citas\n"
        "Los textos se descargan del BOE y se dividen por artículos, considerandos y anexos. Una cita solo se da "
        "por buena si el fragmento aparece **literalmente** en el artículo y el apartado que se indican (se "
        "ignoran espacios, comillas y mayúsculas). El BOE publica el Reglamento de IA tal como se aprobó en 2024; "
        "por eso la herramienta avisa cuando se cita un apartado que modificó el Ómnibus digital sobre IA "
        "(Reglamento (UE) 2026/1744), que **no cambió la exclusión militar del art. 2.3**.\n\n"
        "#### Límites éticos\n"
        "- Solo sistemas **ficticios** y descritos de forma general, sin datos técnicos de armas reales.\n"
        "- La herramienta **no ayuda a diseñar armas ni a elegir o priorizar objetivos**; si se le pide, se niega.\n"
        "- Es un **apoyo para el análisis jurídico, nunca un dictamen**: una persona debe revisar y validar cada "
        "informe.\n"
        "- Los requisitos que propone son de control jurídico (trazabilidad, supervisión humana, pruebas de "
        "sesgos), no de eficacia militar."
    )
