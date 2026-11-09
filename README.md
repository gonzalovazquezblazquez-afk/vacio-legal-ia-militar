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

## Las empresas dentro del vacío

La IA militar la desarrollan, cada vez más, empresas privadas. El proyecto analiza también qué ocurre con ellas, con un escenario ficticio: **VIGÍA, fabricado por la empresa ficticia Atalaya Defensa, S.L., marca un autobús civil como vehículo militar y acaba siendo atacado.** ¿Quién responde?

| Quién | En uso militar | Por qué |
|---|---|---|
| El Estado | ✅ Sí | Responde de los actos de sus fuerzas armadas y debe indemnizar (Protocolo I, art. 91), pero entre Estados y sin tener que explicar cómo falló la máquina |
| El mando | 〰️ Solo indirectamente | Si sabía o debía saber y no lo impidió (Estatuto de Roma, art. 28; Código Penal, art. 615 bis) |
| El analista | ⚠️ Solo si hubo intención | Los crímenes de guerra exigen «intención y conocimiento» (Estatuto de Roma, art. 30) |
| **La empresa** | ❌ **No responde** | Sin obligaciones de IA (art. 2.3 del Reglamento); la Corte Penal Internacional solo juzga a personas físicas (art. 25.1); y el Código Penal español solo castiga a las personas jurídicas «en los supuestos previstos» (art. 31 bis), que **no incluyen** los delitos contra personas protegidas en conflicto armado (arts. 608 a 614 bis) |
| Directivos e ingenieros | ⚠️ Solo si hubo intención | Como cómplices o cooperadores (Estatuto de Roma, art. 25.3.c; Código Penal, arts. 28 y 29) |

En uso civil, el mismo error obligaría a notificar el incidente (art. 73) y expondría a la empresa a multas (art. 99). En uso militar, la responsabilidad se diluye: es el **hueco de responsabilidad** de la IA militar. La app explica además **cómo responderían la empresa y los Estados** (vender solo a defensa, controles voluntarios como ventaja comercial, revisión del art. 36, control de exportaciones, invocar la seguridad nacional) y **qué peligros supone para la comunidad internacional** (hueco de responsabilidad, errores de distinción a escala, opacidad, proliferación por exportación, fragmentación y poder privado sin estatuto propio).

Las empresas reales del sector (Palantir, Helsing) y el libro *The Technological Republic* aparecen solo como contexto, con hechos públicos enlazados y **sin atribuirles ninguna responsabilidad**.

## Qué hace

1. **🧭 Navegador del régimen jurídico (sin IA).** Describes el sistema y su uso (civil, policial, militar o dual) y el código recorre el árbol de decisión del Reglamento: ámbito (art. 2.3 y considerando 24), prácticas prohibidas (art. 5), alto riesgo (art. 6 y anexo III) y calendario de aplicación. Cada paso cita el artículo que lo justifica. También muestra qué pasaría si el mismo sistema se usara para otra cosa.
2. **⚖️ Comparador «lo que desaparece».** Tabla de 19 obligaciones (gestión de riesgos, datos y sesgos, registros, supervisión humana, notificación de incidentes, derecho a explicación…) y qué queda de cada una en uso militar: ❌ no existe (12), 〰️ solo indirectamente (5) o 🟡 parcialmente (2), frente a la revisión del art. 36 y los principios de distinción, proporcionalidad y precauciones del Protocolo Adicional I.
3. **🤖 Informe del vacío (IA).** Claude analiza la descripción de un sistema ficticio y prepara un informe: clasificación si fuera civil, obligaciones que pierde en uso militar, riesgos sin cubrir y requisitos que podrían adoptarse voluntariamente (por ejemplo, dentro de la revisión del art. 36).
4. **🏢 Empresas, Estados y riesgos.** El escenario de responsabilidad, las respuestas previsibles de la empresa y de los Estados, y los peligros para la comunidad internacional. El informe de IA incluye también estos apartados.
5. **Casos de ejemplo:** la misma tecnología en salvamento, policía, ejército y uso dual.
6. **Informe en PDF** con estado de validación, y **modo demo** sin clave de la API. Puedes ver el [informe de ejemplo del uso militar](ejemplos/informe_ejercito.pdf).

## La IA propone, el código comprueba, una persona decide

- **Las reglas claras las aplica el código, no la IA.** La IA extrae los hechos del sistema (¿identifica a personas?, ¿prioriza emergencias?, ¿para qué se usa?), pero la clasificación la calcula el navegador. Si la IA opina otra cosa, la aplicación lo señala.
- **Cada cita se verifica contra el texto oficial.** El fragmento debe aparecer palabra por palabra en el artículo **y el apartado** indicados, no en cualquier parte de la norma. Si la IA se inventa una cita o la atribuye al apartado equivocado, se marca con ❌.
- **La IA no puede inventarse obligaciones:** solo puede elegir de la lista cerrada del comparador, escrita a mano a partir del texto oficial.
- **Una persona decide.** El informe es un borrador hasta que alguien lo revisa y lo valida con su nombre; el PDF indica si está validado o no.

## Verificaciones hechas antes de construir

Ningún número de artículo se ha tomado de memoria: todos se han comprobado en los textos oficiales, y `verificar_citas.py` vuelve a comprobar las **137 citas** del proyecto (navegador, comparador, empresas e informes de ejemplo).

| Qué se comprobó | Resultado | Fuente |
|---|---|---|
| Exclusión militar del Reglamento de IA | Confirmada: art. 2.3, párrafos segundo y tercero | [Reglamento (UE) 2024/1689, copia del DOUE en el BOE](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079) |
| Remisión al Derecho internacional público y uso dual | Confirmadas: considerando 24 (incluye que un sistema civil reutilizado con fines militares queda fuera en ese uso) | Ídem |
| Obligaciones de alto riesgo | Confirmados los artículos: 9 (gestión de riesgos), 10 (datos), 11 (documentación), 12 (registros), 13 (transparencia), 14 (supervisión humana; 14.5, doble verificación biométrica), 15 (precisión), 17 (calidad), 26 (responsables del despliegue), 27 (impacto en derechos fundamentales), 43 (conformidad), 49 (registro; 49.4, sección no pública para usos policiales), 72 (vigilancia poscomercialización), 73 (incidentes graves), 74 (vigilancia del mercado), 85 (reclamación), 86 (explicación), 99 (sanciones) | Ídem |
| Prohibiciones y clasificación | Confirmados: art. 5.1.h) y 5.2-5.4 (identificación biométrica en tiempo real), art. 6.2-6.4, anexo III, puntos 1.a), 5.d) y 6; definiciones del art. 3, puntos 41, 42, 44 y 46 | Ídem |
| **Reforma de 2026 (Ómnibus digital sobre IA)** | El Reglamento (UE) 2026/1744 **no modifica el art. 2.3 ni el art. 5.1.h)**, pero retrasa las obligaciones de alto riesgo del anexo III al **2 de diciembre de 2027** y sustituye el art. 4 (alfabetización en IA), entre otros cambios. Como el BOE publica el texto original, la aplicación avisa cuando se cita un apartado modificado | [Reglamento (UE) 2026/1744, PDF del DOUE en el BOE](https://www.boe.es/doue/2026/1744/L00001-00041.pdf) |
| ¿El Convenio del Consejo de Europa excluye la defensa? | **Sí, confirmado: art. 3.4** («No entran en el ámbito de aplicación del presente Convenio las materias relativas a la defensa nacional»). Además, el art. 3.2 permite no aplicarlo a la seguridad nacional | [Convenio Marco del Consejo de Europa, DO L 2026/1081, PDF en el BOE](https://www.boe.es/doue/2026/1081/L00001-00013.pdf) |
| ¿Puede una empresa responder penalmente por crímenes de guerra? | **Ante la Corte Penal Internacional, no**: solo personas naturales (Estatuto de Roma, art. 25.1). **En España, tampoco como persona jurídica**: el art. 31 bis del Código Penal solo se aplica «en los supuestos previstos en este Código», y ninguno de los arts. 608 a 615 bis lo prevé (comprobado en el texto consolidado). Sí pueden responder sus directivos como personas físicas, si hubo intención | [Estatuto de Roma, BOE-A-2002-10139](https://www.boe.es/buscar/act.php?id=BOE-A-2002-10139) · [Código Penal, BOE-A-1995-25444](https://www.boe.es/buscar/act.php?id=BOE-A-1995-25444) |
| Control de exportaciones de tecnología militar en la UE | Confirmado: el criterio 2.c) obliga a denegar la licencia si hay «riesgo manifiesto» de violaciones graves del Derecho internacional humanitario (el texto oficial dice literalmente «riego»). La Decisión (PESC) 2019/1560 modificó la Posición Común sin tocar ese criterio | [Posición Común 2008/944/PESC, PDF del DOUE en el BOE](https://www.boe.es/doue/2008/335/L00099-00103.pdf) |
| Protocolo Adicional I publicado en el BOE | Confirmados los arts. 35 (35.2: males superfluos), 36 (armas nuevas), 48 (distinción), 51 (51.4, ataques indiscriminados; 51.5.b, proporcionalidad), 57 (precauciones), 82 (asesores jurídicos), 85-87 (infracciones y deberes de los jefes) y 91 (responsabilidad del Estado por sus fuerzas armadas), el art. 1.1 («respetar y hacer respetar») y las **declaraciones de España** al ratificarlo (se aplica «exclusivamente a las armas convencionales»; las decisiones de los mandos se basan en la información disponible en el momento) | [BOE núm. 177, de 26 de julio de 1989 (BOE-A-1989-17696)](https://www.boe.es/buscar/doc.php?id=BOE-A-1989-17696) |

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
| `legislacion/descargar_textos.py` | Descarga del BOE los siete textos oficiales y los divide en artículos, considerandos y anexos (`normas.json`) |
| `normas.py` | La cita como objeto (`Cita`), la verificación literal por artículo y apartado, y la lista de apartados que modificó el Ómnibus |
| `regimen.py` | El navegador: árbol de decisión del Reglamento de IA, con su cita en cada paso |
| `obligaciones.py` | El comparador: 19 obligaciones y lo que queda de cada una en uso militar |
| `empresas.py` | El escenario de responsabilidad, las respuestas de empresas y Estados, los peligros internacionales y el contexto del sector |
| `informe_ia.py` | La llamada a Claude (`claude-opus-5-5`, salidas estructuradas con Pydantic), las instrucciones y los límites éticos, y las comprobaciones del código |
| `casos.py` | Los cuatro usos de VIGÍA (salvamento, policía, ejército y uso dual) |
| `casos/informes_ejemplo.json` | Informes de ejemplo **preparados de antemano** para el modo demo (no generados en directo) |
| `informe.py` | Genera el informe en PDF |
| `app.py` | La interfaz web |
| `verificar_citas.py` | Comprueba todas las citas y los resultados de los casos; termina con error si algo falla |
| `fuentes/` | Fuente DejaVu Sans para el PDF (licencia en `fuentes/LICENSE-DejaVu.txt`) |

## Informe y publicación

- [`docs/informe_investigacion.html`](docs/informe_investigacion.html): informe de investigación en tres partes (la carencia de la regulación, la actuación de la ONU, la UE y otras regiones, y el caso Palantir con la defensa que haría un jurista de la empresa ante las organizaciones internacionales). Sus citas se han comprobado con el mismo verificador.
- [`linkedin/`](linkedin/): documento de 12 páginas para LinkedIn (`vacio_legal_ia_militar_linkedin.pdf`, generado con `crear_carrusel.py`), textos de los posts y créditos de las imágenes.

Las fuentes de la ONU (Carta, resoluciones 78/241, 79/239 y 80/58 de la Asamblea General, principios rectores de 2019 sobre armas autónomas y Artículos sobre responsabilidad del Estado) también están en `normas.json` y en el verificador.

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
- No se analizan la responsabilidad civil o contractual de las empresas, el control de exportaciones de productos de doble uso (Reglamento (UE) 2021/821) ni las modificaciones de la Posición Común 2008/944/PESC posteriores a 2019.
- La frontera entre seguridad pública (dentro del Reglamento) y seguridad nacional (fuera) no está definida en el Reglamento y merece un análisis propio.

## Autor

Gonzalo Vázquez Blázquez, estudiante de Derecho en la Universidad de Sevilla. Proyecto de aprendizaje sobre Derecho Internacional, regulación de la IA y uso de la IA con trazabilidad y control humano.
