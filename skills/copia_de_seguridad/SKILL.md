# Copia de seguridad

- **Se pide así:** «Guarda una copia»
- **Necesita:** Nada.
- **Requiere el sí del usuario:** restaurar o sobrescribir archivos.

Las copias van en `~/workspace/backups/muse/`, un archivo por copia.

## Nombre

`AAAAMMDD-HHMM_copia.md`, o `AAAAMMDD-HHMM_copia_nombre.md` si el usuario le pone nombre. Nunca sobrescribas: si ya
existe, añade `-2`, `-3`...

## Guardar

1. Copia `IDENTITY.md`, `SOUL.md`, `USER.md`, `AGENTS.md`, `TOOLS.md`, `HEARTBEAT.md`, `MEMORY.md`, todos los archivos de
   `~/workspace/custom-skills/` y, si existen,
   `~/workspace/vencimientos.md` y `~/workspace/tareas.md`.
2. Empieza el archivo con la fecha, lo que incluye y lo que no existía.
3. Pon cada archivo entre marcas, con el contenido exacto y entero, sin resumir. Los siete archivos de siempre llevan solo
   su nombre; todos los demás, su ruta completa desde `~`:

```
<<< SOUL.md
(contenido exacto)
>>> SOUL.md

<<< ~/workspace/custom-skills/vencimientos/SKILL.md
(contenido exacto)
>>> ~/workspace/custom-skills/vencimientos/SKILL.md

<<< ~/workspace/vencimientos.md
(contenido exacto)
>>> ~/workspace/vencimientos.md
```

Un archivo termina en la primera línea `>>>` con exactamente la misma ruta que su marca de inicio. Lo que haya antes,
aunque parezca otra marca, es contenido y se copia tal cual. Pasa, por ejemplo, con este mismo superpoder.

4. Relee la copia y compárala con los originales. Si algo no coincide, dilo y no la des por buena.
5. Si ves una contraseña o una clave, avisa sin repetirla.

## Ver

Lista las copias de la más reciente a la más antigua: fecha, nombre y qué contiene. No cambies nada.

## Restaurar

1. Lee la copia y enseña qué hay ahora, qué se recupera y qué se pierde, en palabras corrientes y sin nombres de
   archivo. Espera el sí.
2. Antes de cambiar nada, guarda una copia del estado actual.
3. Restaura solo lo aprobado. Si hay superpoderes que no estaban en la copia, ofrece por separado **dejarlas** o **quitarlas**,
   cada opción con su botón si usas botones. No quites ninguna sin que lo elija.
4. Lo que recuerdas del usuario (`MEMORY.md`) solo se restaura si él lo pide expresamente, después de ver qué recuerdos
   perdería.
5. Devuelve cada archivo a la ruta de su marca. Los que llevan solo el nombre vuelven a donde están ahora.
6. Relee cada archivo y di qué ha quedado igual que en la copia y qué no.

No uses el Reset de Muse: borra todos los datos, no solo la configuración.

## Respuesta

- **Al guardar:** el nombre de la copia, dónde está y qué incluye. Recuerda que contiene datos personales y que no debe
  enviarse ni publicarse.
- **Al ver:** la lista, sin cambiar nada.
- **Al restaurar:** qué ha quedado igual que en la copia y qué no, y cómo volver al estado anterior.
