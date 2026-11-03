# ⚖️ El vacío legal de la IA militar

### Mismo sistema, tres usos, tres leyes

Aplicación web que muestra, con los textos oficiales en la mano, qué le pasa a un mismo sistema de inteligencia artificial cuando cambia de uso: **en salvamento marítimo tiene una veintena de obligaciones; en manos de la policía puede estar prohibido; en manos del ejército queda fuera del Reglamento europeo de IA** y solo le alcanzan los principios generales del Derecho Internacional Humanitario.

> ⚖️ **Aviso:** herramienta de aprendizaje y apoyo al análisis jurídico, **no un dictamen**. Solo analiza sistemas ficticios descritos de forma general. No ayuda a diseñar armas ni a elegir objetivos.

| La misma tecnología (VIGÍA, ficticia: detecta personas y vehículos en vídeo de dron) | Régimen jurídico |
|---|---|
| 🛟 **Salvamento marítimo**: prioriza qué unidad de rescate enviar primero | 🟠 **Alto riesgo** (art. 6.2 y anexo III, punto 5.d): gestión de riesgos, registros, supervisión humana… |
| 🚓 **Policía**: compara al momento las caras de los manifestantes con una base de datos | ⛔ **Práctica prohibida** (art. 5.1.h): identificación biométrica remota en tiempo real en espacios públicos |
| 🪖 **Ejército**: muestra las detecciones a analistas de inteligencia en un conflicto armado | ⚪ **Fuera del Reglamento** (art. 2.3): solo principios generales del Protocolo Adicional I |

## El vacío legal, en cuatro pasos

1. **El Reglamento de IA excluye lo militar.** El art. 2.3 del Reglamento (UE) 2024/1689 dice que no se aplica a los sistemas que se usen «exclusivamente con fines militares, de defensa o de seguridad nacional, independientemente del tipo de entidad que lleve a cabo estas actividades».
2. **Y remite al Derecho internacional.** Su considerando 24 explica que esas actividades están sujetas al Derecho internacional público, que «es el marco jurídico más adecuado para la regulación de los sistemas de IA en el contexto del uso de la fuerza letal».
3. **Pero ese Derecho no habla de IA.** El Protocolo Adicional I a los Convenios de Ginebra contiene principios generales (distinción, proporcionalidad, precauciones) y obliga a revisar la legalidad de las armas y los «medios o métodos de guerra» nuevos (art. 36), pero no exige registros, pruebas de sesgos, supervisión humana del sistema ni notificación de fallos.
4. **Y el primer tratado sobre IA tampoco.** El Convenio Marco del Consejo de Europa sobre IA establece que «no entran en el ámbito de aplicación del presente Convenio las materias relativas a la defensa nacional» (art. 3.4).

**El matiz clave:** la exclusión solo vale si el uso es *exclusivamente* militar. Un sistema que se comercializa a la vez para usos militares y civiles (uso dual) sí entra en el Reglamento, aunque el uso que haga el ejército siga fuera (considerando 24).

## Qué hace

1. **🧭 Navegador del régimen jurídico (sin IA).** Describes el sistema y su uso (civil, policial, militar o dual) y el código recorre el árbol de decisión del Reglamento: ámbito (art. 2.3 y considerando 24), prácticas prohibidas (art. 5), alto riesgo (art. 6 y anexo III) y calendario de aplicación. Cada paso cita el artículo que lo justifica. También muestra qué pasaría si el mismo sistema se usara para otra cosa.
2. **⚖️ Comparador «lo que desaparece».** Tabla de 19 obligaciones (gestión de riesgos, datos y sesgos, registros, supervisión humana, notificación de incidentes, derecho a explicación…) y qué queda de cada una en uso militar: ❌ no existe (12), 〰️ solo indirectamente (5) o 🟡 parcialmente (2), frente a la revisión del art. 36 y los principios de distinción, proporcionalidad y precauciones del Protocolo Adicional I.
3. **🤖 Informe del vacío (IA).** Claude analiza la descripción de un sistema ficticio y prepara un informe: clasificación si fuera civil, obligaciones que pierde en uso militar, riesgos sin cubrir y requisitos que podrían adoptarse voluntariamente (por ejemplo, dentro de la revisión del art. 36).
4. **Casos de ejemplo:** la misma tecnología en salvamento, policía, ejército y uso dual.
5. **Informe en PDF** con estado de validación, y **modo demo** sin clave de la API. Puedes ver el [informe de ejemplo del uso militar](ejemplos/informe_ejercito.pdf).

## La IA propone, el código comprueba, una persona decide

- **Las reglas claras las aplica el código, no la IA.** La IA extrae los hechos del sistema (¿identifica a personas?, ¿prioriza emergencias?, ¿para qué se usa?), pero la clasificación la calcula el navegador. Si la IA opina otra cosa, la aplicación lo señala.
- **Cada cita se verifica contra el texto oficial.** El fragmento debe aparecer palabra por palabra en el artículo **y el apartado** indicados, no en cualquier parte de la norma. Si la IA se inventa una cita o la atribuye al apartado equivocado, se marca con ❌.
- **La IA no puede inventarse obligaciones:** solo puede elegir de la lista cerrada del comparador, escrita a mano a partir del texto oficial.
- **Una persona decide.** El informe es un borrador hasta que alguien lo revisa y lo valida con su nombre; el PDF indica si está validado o no.

## Verificaciones hechas antes de construir

Ningún número de artículo se ha tomado de memoria: todos se han comprobado en los textos oficiales, y `verificar_citas.py` vuelve a comprobar las **97 citas** del proyecto (navegador, comparador e informes de ejemplo).

| Qué se comprobó | Resultado | Fuente |
|---|---|---|
| Exclusión militar del Reglamento de IA | Confirmada: art. 2.3, párrafos segundo y tercero | [Reglamento (UE) 2024/1689, copia del DOUE en el BOE](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079) |
| Remisión al Derecho internacional público y uso dual | Confirmadas: considerando 24 (incluye que un sistema civil reutilizado con fines militares queda fuera en ese uso) | Ídem |
| Obligaciones de alto riesgo | Confirmados los artículos: 9 (gestión de riesgos), 10 (datos), 11 (documentación), 12 (registros), 13 (transparencia), 14 (supervisión humana; 14.5, doble verificación biométrica), 15 (precisión), 17 (calidad), 26 (responsables del despliegue), 27 (impacto en derechos fundamentales), 43 (conformidad), 49 (registro; 49.4, sección no pública para usos policiales), 72 (vigilancia poscomercialización), 73 (incidentes graves), 74 (vigilancia del mercado), 85 (reclamación), 86 (explicación), 99 (sanciones) | Ídem |
| Prohibiciones y clasificación | Confirmados: art. 5.1.h) y 5.2-5.4 (identificación biométrica en tiempo real), art. 6.2-6.4, anexo III, puntos 1.a), 5.d) y 6; definiciones del art. 3, puntos 41, 42, 44 y 46 | Ídem |
| **Reforma de 2026 (Ómnibus digital sobre IA)** | El Reglamento (UE) 2026/1744 **no modifica el art. 2.3 ni el art. 5.1.h)**, pero retrasa las obligaciones de alto riesgo del anexo III al **2 de diciembre de 2027** y sustituye el art. 4 (alfabetización en IA), entre otros cambios. Como el BOE publica el texto original, la aplicación avisa cuando se cita un apartado modificado | [Reglamento (UE) 2026/1744, PDF del DOUE en el BOE](https://www.boe.es/doue/2026/1744/L00001-00041.pdf) |
| ¿El Convenio del Consejo de Europa excluye la defensa? | **Sí, confirmado: art. 3.4** («No entran en el ámbito de aplicación del presente Convenio las materias relativas a la defensa nacional»). Además, el art. 3.2 permite no aplicarlo a la seguridad nacional | [Convenio Marco del Consejo de Europa, DO L 2026/1081, PDF en el BOE](https://www.boe.es/doue/2026/1081/L00001-00013.pdf) |
| Protocolo Adicional I publicado en el BOE | Confirmados los arts. 35 (35.2: males superfluos), 36 (armas nuevas), 48 (distinción), 51 (51.4, ataques indiscriminados; 51.5.b, proporcionalidad), 57 (precauciones), 82 (asesores jurídicos), 85-87 (infracciones y deberes de los jefes) y las **declaraciones de España** al ratificarlo (se aplica «exclusivamente a las armas convencionales»; las decisiones de los mandos se basan en la información disponible en el momento) | [BOE núm. 177, de 26 de julio de 1989 (BOE-A-1989-17696)](https://www.boe.es/buscar/doc.php?id=BOE-A-1989-17696) |

EUR-Lex bloquea las descargas automáticas, por eso todos los textos se descargan del BOE (sus copias del Diario Oficial de la UE).

## Cómo funciona

```
BOE (HTML y PDF del DOUE) ──► legislacion/descargar_textos.py ──► normas.json (troceado por artículos)
                                                                        │
          ┌─────────────────────────────────────────────────────────────┤ normas.py: verificación de citas
          ▼                                ▼                            ▼
   regimen.py (navegador,          obligaciones.py              informe_ia.py ──► API de Claude
   reglas en código)               (comparador)                 (salida estructurada + comprobación por código)
          └────────────────┬───────────────┴────────────────────────────┘
                           ▼
            app.py (Streamlit) ──► informe.py (PDF)
```

| Archivo | Qué contiene |
|---|---|
| `legislacion/descargar_textos.py` | Descarga del BOE los cuatro textos oficiales y los divide en artículos, considerandos y anexos (`normas.json`) |
| `normas.py` | La cita como objeto (`Cita`), la verificación literal por artículo y apartado, y la lista de apartados que modificó el Ómnibus |
| `regimen.py` | El navegador: árbol de decisión del Reglamento de IA, con su cita en cada paso |
| `obligaciones.py` | El comparador: 19 obligaciones y lo que queda de cada una en uso militar |
| `informe_ia.py` | La llamada a Claude (`claude-opus-5-5`, salidas estructuradas con Pydantic), las instrucciones y los límites éticos, y las comprobaciones del código |
| `casos.py` | Los cuatro usos de VIGÍA (salvamento, policía, ejército y uso dual) |
| `casos/informes_ejemplo.json` | Informes de ejemplo **preparados de antemano** para el modo demo (no generados en directo) |
| `informe.py` | Genera el informe en PDF |
| `app.py` | La interfaz web |
| `verificar_citas.py` | Comprueba todas las citas y los resultados de los casos; termina con error si algo falla |
| `fuentes/` | Fuente DejaVu Sans para el PDF (licencia en `fuentes/LICENSE-DejaVu.txt`) |

## Instalación

Necesitas Python 3.13.

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py
```

Sin clave de la API funciona en **modo demo**. Para generar informes nuevos, copia `.env.example` como `.env` y pega tu clave de la API de Anthropic.

Comprobar todas las citas:

```bash
.venv/bin/python verificar_citas.py
```

Volver a descargar los textos oficiales (por ejemplo, si cambia la ley):

```bash
.venv/bin/pip install -r requirements-descarga.txt
.venv/bin/python legislacion/descargar_textos.py
```

## Límites éticos

- **Solo sistemas ficticios**, descritos de forma general, **sin datos técnicos de armas reales**.
- **La herramienta no ayuda a diseñar armas ni a elegir o priorizar objetivos.** Si una descripción lo pide, la IA debe marcarla como fuera de alcance y la aplicación no muestra informe.
- **Es un apoyo para el análisis jurídico, nunca un dictamen.** Una persona debe revisar y validar cada informe.
- Los requisitos voluntarios que propone son de **control jurídico** (trazabilidad, supervisión humana, pruebas de sesgos, notificación de errores), no de eficacia militar.

## Limitaciones conocidas

- El BOE publica el Reglamento de IA tal como se aprobó en 2024. La aplicación avisa de los apartados modificados por el Reglamento (UE) 2026/1744, pero no incorpora su nueva redacción salvo en los pasos que lo citan directamente.
- La verificación comprueba la norma, el artículo (o considerando o anexo) y el apartado; la letra se muestra pero no se comprueba por separado.
- El navegador solo revisa los usos del anexo III relevantes para estos casos (biometría, emergencias y usos policiales); no es una clasificación completa.
- Solo se analiza Derecho escrito publicado en el BOE o el DOUE. No se cubren el Derecho internacional consuetudinario, el Derecho internacional de los derechos humanos ni las negociaciones internacionales en curso.
- La frontera entre seguridad pública (dentro del Reglamento) y seguridad nacional (fuera) no está definida en el Reglamento y merece un análisis propio.

## Autor

Gonzalo Vázquez Blázquez, estudiante de Derecho en la Universidad de Sevilla. Proyecto de aprendizaje sobre Derecho Internacional, regulación de la IA y uso de la IA con trazabilidad y control humano.
