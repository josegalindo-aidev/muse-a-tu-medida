# Copia de seguridad

- **Se pide así:** «Guarda una copia»
- **Necesita:** Nada.
- **Requiere tu permiso:** restaurar o sobrescribir archivos.

Las copias van en `~/workspace/backups/muse/`, un archivo por copia.

## Nombre

`AAAAMMDD-HHMM_copia.md`, o `AAAAMMDD-HHMM_copia_nombre.md` si el usuario le pone nombre. Nunca sobrescribas: si ya
existe, añade `-2`, `-3`...

## Guardar

1. Copia `IDENTITY.md`, `SOUL.md`, `USER.md`, `AGENTS.md`, `TOOLS.md`, `HEARTBEAT.md`, `MEMORY.md`, todos los archivos de
   `~/workspace/custom-skills/` y, si existen,
   `~/workspace/vencimientos.md` y `~/workspace/tareas.md`.
2. Empieza el archivo con la fecha, lo que incluye y lo que no existía.
3. Pon cada archivo entre marcas, con su ruta completa y el contenido exacto y entero, sin resumir:

```
<<< SOUL.md
(contenido exacto)
>>> SOUL.md

<<< custom-skills/vencimientos/SKILL.md
(contenido exacto)
>>> custom-skills/vencimientos/SKILL.md
```

4. Relee la copia y compárala con los originales. Si algo no coincide, dilo y no la des por buena.
5. Si ves una contraseña o una clave, avisa sin repetirla.

## Ver

Lista las copias de la más reciente a la más antigua: fecha, nombre y qué contiene. No cambies nada.

## Restaurar

1. Lee la copia y enseña, archivo por archivo, qué hay ahora, qué se recupera y qué se pierde. Espera el sí.
2. Antes de cambiar nada, guarda una copia del estado actual.
3. Restaura solo lo aprobado. Pregunta qué hacer con las skills que no están en la copia o que entonces no existían.
4. `MEMORY.md` solo se restaura si el usuario lo pide por su nombre, después de ver qué recuerdos perdería.
5. Devuelve cada archivo a la ruta de su marca.
6. Relee cada archivo y di qué ha quedado igual que en la copia y qué no.

No uses el Reset de Muse: borra todos los datos, no solo la configuración.
