# Muse a tu medida

Convierte Muse, el asistente de Meta, en tu asistente personal: que lleve tu agenda y tus tareas, revise lo que vas a
enviar y guarde copias para volver atrás cuando quieras. **No cambia nada sin tu sí.**

No hace falta saber programar. Proyecto de la comunidad, sin relación con Meta.

[Empieza](#empieza) · [Qué sabe hacer](#qué-sabe-hacer) · [Copias](#copias-y-volver-atrás) · [Seguridad](#seguridad) ·
[Guías](#guías)

## Empieza

Necesitas ser mayor de 18 años y tener cuenta en [muse.ai](https://muse.ai), disponible en España y el resto de la Unión
Europea. Gmail y Google Calendar son opcionales.

**1.** Copia este mensaje y pégalo en el chat de Muse (el botón para copiar está a la derecha del recuadro):

```text
Lee MUSE.md en https://github.com/josegalindo-aidev/muse-a-tu-medida y enséñame el menú.
No cambies nada hasta que yo te diga que sí.
```

**2.** Elige «Configurarme» y contesta cinco preguntas: cómo llamarte, para qué lo quieres, cómo te gusta que te hable...

**3.** Revisa la propuesta. Muse te dice qué tienes ahora y qué tendrías después. Aprueba todo, una parte o nada.

**4.** Antes de cambiar nada, guarda una copia llamada `antes-de-instalar`.

> Proyecto reciente: la instalación y las copias aún se están probando. Si algo falla,
> [cuéntalo aquí](https://github.com/josegalindo-aidev/muse-a-tu-medida/issues).

## Qué sabe hacer

Cada «superpoder» (en Muse, *skill*) es una instrucción para una tarea concreta. Se usan hablando normal.

**La base, para todo el mundo**

| Superpoder | Di, por ejemplo |
|---|---|
| Gestionar la agenda | «Ponme cita el jueves por la tarde» |
| Revisar mis tareas | «¿Qué tengo pendiente?» |
| Revisar antes de enviar | «Revisa esto antes de mandarlo» |
| Copia de seguridad | «Guarda una copia» |

**Según lo que necesites**

| Superpoder | Di, por ejemplo |
|---|---|
| Preparar la semana | «Prepárame la semana» |
| Vencimientos | «Avísame antes de que caduque el seguro» |
| Avisos de correo (necesita Gmail) | «Avísame si escribe mi gestoría» |
| Entender un documento | «Explícame esta carta» |
| Reclamar o devolver | «Quiero reclamar este pedido» |
| Comparar compras | «¿Cuál de estos dos me conviene?» |
| Ordenar la memoria | «Haz limpieza de memoria» |
| Recordar mis correcciones | «Apunta esto para que no vuelva a pasar» |

Más frases listas para copiar en los [ejemplos](docs/EJEMPLOS.md).

### Correo y calendario

Con Gmail y Google Calendar conectados, Muse puede sacar citas y pendientes de tus correos y llevar tu agenda. Tú decides
si los conectas, y no envía ni cambia nada sin tu sí. Sin ellos, te pide los datos.

## Copias y volver atrás

| Di | Qué pasa |
|---|---|
| «Guarda una copia» | Crea un archivo como `20261217-1830_copia.md` |
| «Ver mis copias» | Las lista por fecha |
| «Vuelve a la copia antes-de-instalar» | Te enseña qué cambiaría y espera tu sí |

Si Muse no te entiende, pega otra vez el mensaje de [Empieza](#empieza) y elige la opción en el menú.

**Ten en cuenta:**

- Las copias incluyen tus datos. No las envíes ni las publiques.
- No incluyen conectores, tareas programadas, conversaciones, ni el diario y las notas sobre personas de Muse.
- Se guardan dentro de Muse: se pierden si borras la cuenta o usas **Reset**.

## Ponerte al día

El proyecto va mejorando. Si ya lo tienes instalado, pega otra vez el mensaje de [Empieza](#empieza) y elige
«Actualizarme». Muse compara lo que tienes con lo que hay ahora, te cuenta las novedades y tú decides cuáles quieres. No
toca tus datos y antes guarda una copia.

## Seguridad

- Lee lo que instalas, o pídele a Muse que te lo explique.
- Nunca escribas contraseñas, claves ni datos del banco.
- Revisa en **Ajustes → Controles de datos** si tus conversaciones se usan para entrenar modelos.
- Lee el texto definitivo antes de aprobar un envío, una publicación o un borrado.

Más en los [consejos de seguridad](docs/SEGURIDAD.md).

## Guías

| Quiero... | Leer |
|---|---|
| Frases para pedir cosas | [Ejemplos](docs/EJEMPLOS.md) |
| Ajustar cómo me habla y trabaja | [Guía rápida](docs/GUIA.md) |
| Saber si la instalación funciona | [Pruebas](docs/PRUEBAS.md) |
| Protegerme | [Seguridad](docs/SEGURIDAD.md) |
| Entender qué archivo es cada cosa | [Archivos de Muse](docs/ARCHIVOS.md) |

El resto de carpetas (`config/`, `skills/`, `scripts/`), `MUSE.md` y `PAQUETE.md` son lo que lee Muse. No tienes que
tocarlos.

## Licencia y créditos

[Licencia MIT](LICENSE). [Créditos](docs/CREDITOS.md).
