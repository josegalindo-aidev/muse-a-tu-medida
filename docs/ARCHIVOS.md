[← Volver al inicio](../README.md)

# Qué es cada archivo

No necesitas saber esto para usar el proyecto. Es para quien quiera entender qué guarda Muse.

Revisado el 2026-12-15 en la web de Muse, en **Biblioteca > Archivos del sistema**. Muse cambia a menudo: cada archivo
lleva arriba una nota, «About this file», que dice si sigue en uso. Fíate de esa nota antes que de esta tabla.

## Merece la pena

| Archivo | En cristiano | Cuándo lo lee |
|---|---|---|
| `IDENTITY.md` | Su DNI | Al empezar cada conversación |
| `SOUL.md` | Su carácter | En cada conversación |
| `MEMORY.md` | Lo que recuerda de ti | Al empezar cada conversación |
| `USER.md` | Tu ficha | Al empezar cada conversación |
| `AGENTS.md` | Su manual de trabajo | Al empezar cada conversación |
| `TOOLS.md` | Chuleta de tus aparatos y cuentas | Al empezar cada conversación |
| `HEARTBEAT.md` | Su lista de rondas | Una rutina de fondo, cada 30 minutos. Vacía, no hace nada |

## No pierdas el tiempo editándolos

| Archivo | Por qué | Qué hacer |
|---|---|---|
| `PROACTIVE_PREFERENCES.md` | Muse ya no lo lee | Dile en el chat qué avisos quieres |
| `workspace/cron.d/` | Son copias de tus tareas | Cambia la tarea en el chat |
| `docs/` | Manuales de Muse, se reemplazan al actualizar | Léelos, están muy bien |
| `NOTES.md` de `self_improvement/` | Los reescribe cada trabajo de fondo | Léelos para ver qué ha cambiado sobre ti |
| `workspace/system/system_prompt.md` | Es una copia | Solo lectura |

## Para curiosos

- `workspace/custom-skills/`: tus superpoderes. Cada uno es una carpeta con `SKILL.md` (qué hacer) y `skill.yaml` (cuándo usarlo).
- `dreams/alignment/`: lo que Muse ha concluido sobre cómo tratarte.
- `memory/`: su diario, y notas sobre personas y grupos.
