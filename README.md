# Muse a tu medida

Convierte Muse, el asistente de Meta, en tu asistente personal: que lleve tu agenda y tus tareas, revise lo que vas a
enviar y guarde copias para volver atrás cuando quieras. **Está pensado para no cambiar nada sin tu sí.**

No hace falta saber programar. Proyecto de la comunidad, sin relación con Meta.

## Tu recorrido

| Paso | Qué haces | Dónde |
|---|---|---|
| 1 | Instalar, unos minutos de chat | [Empieza](#empieza) |
| 2 | Comprobar que puedes volver atrás | [Prueba de copias](docs/PRUEBAS.md#prueba-4--que-las-copias-funcionan) |
| 3 | Usarlo en el día a día | [Qué sabe hacer](#qué-sabe-hacer) |
| 4 | Ajustarlo o ponerte al día | [Guía rápida](docs/GUIA.md) y [Ponerte al día](#ponerte-al-día) |

¿Algo no va? Mira [Si algo falla](#si-algo-falla).

## Empieza

Necesitas ser mayor de 18 años y tener cuenta en [muse.ai](https://muse.ai), disponible en España y el resto de la Unión
Europea. Gmail y Google Calendar son opcionales.

Antes de empezar, mira en **Ajustes → Controles de datos** si quieres que tus conversaciones se usen para entrenar
modelos.

**1.** Copia este mensaje y pégalo en el chat de Muse (el botón para copiar está a la derecha del recuadro):

```text
Lee el archivo MUSE.md de
https://github.com/josegalindo-aidev/muse-a-tu-medida
y enséñame el menú.
No cambies nada hasta que yo te diga que sí.
```

**2.** Elige «Configurarme» y contesta cinco preguntas: cómo llamarte, para qué lo quieres, cómo te gusta que te hable...

**3.** Revisa la propuesta. Muse te dice qué tienes ahora y qué tendrías después. Aprueba todo, una parte o nada.

**4.** Antes de cambiar nada, guarda una copia llamada `antes-de-instalar`.

> Instalar, actualizar, guardar copias y «Comparar compras» se han probado en dos cuentas de Muse. Volver atrás y el
> resto de superpoderes aún se están afinando. Si algo falla, [cuéntalo aquí](https://github.com/josegalindo-aidev/muse-a-tu-medida/issues).

## Qué sabe hacer

Cada «superpoder» (en Muse, *skill*) es una instrucción para una tarea concreta. Se usan hablando normal.

**La base, para todo el mundo**

| Superpoder | Di, por ejemplo |
|---|---|
| Gestionar la agenda | «Ponme cita con el dentista el jueves por la tarde» |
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
| Comparar compras | «¿Cuál me conviene comprar?» |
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

## Si algo falla

| Pasa esto | Prueba esto |
|---|---|
| Muse dice que no puede abrir el enlace o que no existe | Mira que ponga `muse-a-tu-medida`, con «d», abre un chat nuevo y repite. Si te pide permiso para entrar en github.com, permítelo una vez |
| Muse pide instalar algo en GitHub | No hace falta: el proyecto es público. Dile: «Ábrelo como una página web» |
| No te enseña el menú | Escribe: «Lee MUSE.md y enséñame las opciones del menú» |
| Cambió algo que no querías | Di «Vuelve a la copia antes-de-instalar» |
| No entiendes la propuesta | Di «Explícamelo con un ejemplo, sin nombres de archivo» |
| Un superpoder no responde | Pregunta «¿Qué superpoderes tienes instalados?» |
| La ventana de Google se cierra nada más abrirse | Sigue sin conectarlo, es opcional. Más tarde, prueba con otro navegador o permite las ventanas emergentes de muse.ai |
| No llegan los avisos de correo | No son inmediatos. Comprueba que Gmail sigue conectado |

Si sigue sin ir, [cuéntalo aquí](https://github.com/josegalindo-aidev/muse-a-tu-medida/issues) (necesitas una cuenta
gratuita de GitHub). No pegues datos personales: es público.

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

`config/`, `skills/`, `MUSE.md` y `PAQUETE.md` son lo que lee Muse. `scripts/` es para quien mantiene el proyecto. No
tienes que tocar nada de eso.

### Para quien mantiene el proyecto

`PAQUETE.md` se genera a partir de `config/` y `skills/`. Tras cambiar cualquiera de los dos, ejecuta
`python3 scripts/generar_paquete.py`.

Antes de subir cambios, ejecuta `python3 scripts/comprobar.py`. Revisa que `PAQUETE.md` esté al día, que cada
superpoder tenga su formato, que ninguno sea demasiado largo ni contenga órdenes peligrosas y que los
enlaces funcionen. GitHub lo ejecuta también en cada pull request.

## Licencia y créditos

[Licencia MIT](LICENSE). [Créditos](docs/CREDITOS.md).
