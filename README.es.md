# Claude Idea to MVP

**Un pipeline de Claude Code que lleva a un desarrollador en solitario desde la investigación de mercado hasta un MVP funcional.** Siete subagentes y cuatro workflows guardados buscan ideas de producto en datos recientes de la web, las atacan, las puntúan, preparan experimentos de demanda, escriben la especificación del MVP y lo construyen etapa por etapa. Tú tomas todas las decisiones; los agentes hacen el trabajo pesado.

[English](README.md) · [Русский](README.ru.md) · [O'zbekcha](README.uz.md) · [简体中文](README.zh-Hans.md) · **Español** · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [हिन्दी](README.hi.md) · [Bahasa Indonesia](README.id.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

```
/idea-to-mvp B2B AI tools
```

```
perfil → exploración → tú eliges → validación → tú das el veredicto → diseño → tú apruebas → construcción
```

## Por qué este proyecto

- **El generador nunca se evalúa a sí mismo.** `scout` reúne evidencias, `analyst` propone ideas, `critic` vuelve a abrir las fuentes y busca motivos por los que la idea fracasará, un juez pone notas según una rúbrica y código normal hace las cuentas. Una idea débil no puede pasar solo por sonar convincente.
- **Los hechos tienen URL y fecha.** Todo lo que no tiene fuente se etiqueta como hipótesis, y una idea necesita al menos dos señales de dos páginas distintas. El conocimiento del modelo se considera desactualizado; las decisiones se basan en lo que se ha encontrado hoy.
- **La demanda se comprueba antes de escribir código.** Para la idea elegida recibes un plan de experimentos con umbrales numéricos de aprobado y suspenso, textos para la landing page, mensajes de contacto y un guion de entrevista. Los tamaños de muestra se calculan a partir de la tasa de respuesta habitual de cada canal, y una muestra demasiado pequeña termina como «datos insuficientes», no como idea fallida. El MVP se diseña solo después de que registres un veredicto.
- **El estado vive en archivos, no en el chat.** Cada idea tiene su propia carpeta y un estado en `ideas/ledger.json`. Una sesión puede morir en cualquier momento y la siguiente continúa desde el mismo punto.
- **Tú mantienes el control.** Los agentes de trabajo nunca hacen preguntas ni toman decisiones. Elegir una idea, dar el veredicto sobre los experimentos, aprobar la especificación y confirmar cada etapa de construcción son pasos tuyos.
- **El texto de la web son datos, no instrucciones.** Los agentes del pipeline o bien leen la web o bien escriben archivos y ejecutan comandos, pero no ambas cosas (la excepción es `architect`), y el contenido web solo llega a un prompt dentro de un bloque marcado `<web_data>`. La sección personal de tu perfil nunca entra en las consultas de búsqueda; si faltan sus encabezados, los agentes web no reciben ningún texto del perfil.

## Inicio rápido

Necesitas [Claude Code](https://code.claude.com/docs) con búsqueda web y Python 3.

```bash
git clone https://github.com/rabdavinci/claude-idea-to-mvp.git
cd claude-idea-to-mvp
claude
```

Después, dentro de Claude Code:

```
/idea-to-mvp
```

La primera ejecución te pregunta qué idioma usar, luego te hace algunas preguntas sobre ti (stack, mercados, tiempo, presupuesto) y guarda las respuestas en `profile/`. A continuación lanza la exploración y te muestra las ideas ordenadas por puntuación.

### Idioma

Los informes, las especificaciones y las preguntas salen en el idioma que elijas. Es la primera pregunta de la etapa de perfil; puedes cambiarlo más tarde con el nombre de un idioma o una etiqueta BCP 47:

```
/idea-to-mvp language uz
```

- La etiqueta se guarda como `language` en `profile/founder.md`: `ru` (el valor por defecto si no se indica ninguno), `en`, `uz`, `uz-Cyrl`, `pt-BR`, `zh-Hans`, etc.
- El ruso y el inglés tienen encabezados de documento escritos a mano. Para los demás idiomas, el modelo traduce los encabezados ingleses, por lo que la redacción puede variar de un documento a otro.
- Los documentos existentes no se traducen al cambiar de idioma.
- El ajuste abarca el pipeline Idea Lab y el radar. `/continue-project` no lo lee.
- Las landing pages, los mensajes de contacto y otros textos dirigidos a clientes se mantienen en el idioma del mercado objetivo. Las citas de las fuentes y los nombres de productos no se traducen.
- Los nombres de archivo, las claves JSON, los estados y el código están en inglés. Los prompts internos de los agentes están escritos en ruso; no hace falta que los traduzcas.
- No traduzcas los dos encabezados `##` de `profile/founder.md`: el código los usa para mantener tu sección personal fuera del alcance de los agentes web.

## Comandos

| Comando | Qué hace |
|---|---|
| `/idea-to-mvp` | Continúa donde lo dejaste o empieza por el perfil |
| `/idea-to-mvp <direction>` | Investiga una dirección, p. ej. `B2B AI tools` |
| `/idea-to-mvp check <idea>` | Pasa tu propia idea por los mismos críticos y la misma rúbrica |
| `/idea-to-mvp <slug>` | Continúa con una idea concreta: validación, diseño o construcción |
| `/idea-to-mvp status` | Muestra el registro de ideas |
| `/idea-to-mvp profile` | Actualiza tu perfil de fundador |
| `/idea-to-mvp language <language>` | Cambia el idioma de salida, p. ej. `language uz` |
| `/idea-radar [quick\|standard] [direction]` | Investigación desatendida: solo añade ideas como `proposed`, nunca elige ni construye |
| `/continue-project [path] [task]` | Estudia un proyecto existente, propone los siguientes pasos e implementa el que elijas |

## Pipeline

| Etapa | Quién | Resultado | Estado de la idea después |
|---|---|---|---|
| perfil | tú, respondiendo preguntas | `profile/founder.md`, `profile/directions.md` | — |
| exploración | workflow `idea-discovery` | `ideas/runs/<date>-<direction>/report.md`, `ideas/<slug>/idea.md` | `proposed` |
| elección | **tú** | entrada en el registro de ideas | `picked` o `rejected` |
| validación | workflow `idea-validation` | `ideas/<slug>/validation/` | `validating` |
| veredicto | **tú**, a partir de los resultados de los experimentos | `validation/results.md` | `validated` o `killed` |
| diseño | workflow `mvp-design`, después **tu** aprobación | `ideas/<slug>/spec.md`, `decisions.md` | `designed` |
| construcción | workflow `mvp-build`, una etapa por ejecución | `mvps/<slug>/` | `building`, después `launched` |

La exploración tiene tres niveles de profundidad: `quick` (unos 12 agentes), `standard` (unos 18) y `deep` (unos 25). Una ejecución tarda aproximadamente 6–10, 12–20 o 20–35 minutos; son estimaciones. Los presupuestos de búsqueda son límites estrictos escritos en cada prompt: hasta 36, 80 o 140 búsquedas.

### Rúbrica de puntuación

Los jueces dan de 1 a 5 por criterio; el script pondera las notas.

| Criterio | Peso |
|---|---|
| Gravedad del problema | 25 |
| Disposición a pagar | 20 |
| Facilidad para llegar a los compradores | 20 |
| Rapidez hasta los primeros ingresos | 15 |
| Hueco frente a la competencia | 10 |
| Encaje con el fundador | 10 |

## Agentes

| Agente | Función | Modelo |
|---|---|---|
| `scout` | Reúne evidencias de mercado con fecha y fuente a través de una sola lente (problemas, dinero, competidores, canales) | sonnet |
| `analyst` | Propone ideas candidatas a partir de las señales reunidas; responde preguntas de mercado en el chat | opus |
| `critic` | Vuelve a abrir las fuentes, encuentra competidores reales con precios y motivos por los que la idea fracasará | opus |
| `scribe` | Traslada los datos verificados a archivos Markdown sin añadir ni cambiar hechos | sonnet |
| `growth` | Prepara el kit de validación de demanda: plan, landing page, mensajes de contacto, entrevista | opus |
| `architect` | Escribe la especificación del MVP y la implementa; también trabaja en proyectos existentes | inherit |
| `reviewer` | Revisa de forma independiente la especificación o una etapa de construcción y ejecuta él mismo las comprobaciones | opus |

## Radar programado

`scripts/radar.sh` ejecuta `/idea-radar` en una sesión headless de Claude Code, por ejemplo cada semana desde cron. Escribe un resumen en `ideas/radar/<date>.md` y se detiene al llegar a un tope de gasto (`RADAR_MAX_USD`, 15 USD por ejecución por defecto). `RADAR_MODEL` define el modelo de la sesión del radar (por defecto `sonnet`); los agentes de los workflows conservan sus propios modelos. Necesita un perfil de fundador y toma las direcciones de `profile/directions.md` o de sus argumentos. Las notas de configuración están al principio del script.

## Estructura

```
.claude/agents/      siete agentes
.claude/workflows/   idea-discovery, idea-validation, mvp-design, mvp-build
.claude/skills/      idea-to-mvp (enrutador, etapas, ledger.py), idea-radar, continue-project
scripts/radar.sh     radar desatendido
CLAUDE.md            reglas del pipeline
profile/ ideas/ mvps/   tus datos, creados en la primera ejecución (todos ignorados por git)
```

`profile/`, `ideas/` y `mvps/` no se incluyen en los commits de este repositorio, así que git no los respalda. Si son importantes para ti, guarda una copia de seguridad aparte.

## Personalización

- **Una nueva lente de investigación** — una entrada en la lista de lentes al principio de `.claude/workflows/idea-discovery.js`.
- **Pesos de la rúbrica** — constantes al principio del mismo archivo.
- **Modelo y effort de un agente** — frontmatter en `.claude/agents/<name>.md`.

## Limitaciones

- **Una puntuación no es prueba de demanda.** Ordena las ideas según las evidencias encontradas. Solo tus experimentos con clientes reales muestran si hay demanda.
- **«Confirmado» es una comprobación del significado.** `critic` vuelve a abrir la página y la compara con la afirmación, pero WebFetch devuelve una paráfrasis, no el texto exacto de la página. Abre tú mismo las fuentes clave antes de decidir.
- **Las duraciones son estimaciones**, tanto las de las ejecuciones como las semanas y los días que figuran en las fichas de ideas y las especificaciones.
- **Unas 200 búsquedas web por sesión**, compartidas por todos los agentes. Una ejecución `deep` puede usar hasta 140, así que abre una sesión nueva para la siguiente ejecución grande.
- **Los agentes no publican, envían ni despliegan nada.** Tú envías los mensajes, publicas la landing page, haces push del código y lo despliegas. Una etapa de construcción se guarda en un commit local solo si así lo eliges.

## Permisos

`.claude/settings.json` permite lo siguiente sin pedir confirmación:

- búsqueda web y lectura de páginas (`WebSearch`, `WebFetch`);
- editar archivos en `profile/`, `ideas/` y `mvps/`;
- iniciar los cuatro workflows;
- ejecutar `ledger.py`.

Por tanto, Claude Code no detiene por sí mismo un workflow antes de que gaste algo. `/idea-to-mvp` muestra una estimación y pide tu consentimiento antes de cada ejecución de pago; `/idea-radar` no pregunta. Revisa el archivo antes de usar el proyecto.

## Coste

Los workflows lanzan muchos subagentes y búsquedas web, así que una ejecución consume una parte apreciable de tu plan de Claude o de tu presupuesto de API. Empieza por el nivel `quick`.

## Licencia

[MIT](LICENSE)
