# Cómo agregar un recurso

Dale, cualquiera de la carrera puede sumar. Solo pedimos que el recurso lo hayás usado vos y que te haya servido.

## Qué entra

1. Gratis, o con una parte gratis que sirva por sí sola. Si tiene plan pagado, decilo.
2. En español si existe una versión buena. Si solo hay en inglés, igual entra, marcado con (en).
3. Útil para alguna materia o para conseguir trabajo en el área.
4. Que el enlace sea del sitio o del repo oficial, no de un resumen, una copia ni un acortador.

Lo que no entra: cursos pirateados, PDF de libros con derechos de autor, enlaces con referido o publicidad propia.

## Cómo se escribe

Cada recurso es una fila de la tabla de su área, con tres columnas:

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| `[Nombre](enlace) (es)` | Una línea, sin adjetivos de propaganda. Qué tiene y para qué te sirvió | Un ejercicio chico que se pueda hacer el mismo día |

El "pruébalo" es lo más importante. "Leé la documentación" no cuenta. "Hacé una tabla dinámica de ventas por mes" sí.

Escribí como le hablarías a alguien de tu sección: directo, sin frases de folleto. No uses guiones entre palabras ni rayas en el texto.

## Pasos

1. Hacé fork de este repo.
2. Creá una rama: `git checkout -b agrega-nombre-del-recurso`
3. Agregá tu fila en la sección que corresponde, al final de la tabla.
4. Abrí el enlace una vez más para confirmar que funciona.
5. Commit con un mensaje claro: `Agrega Learn Git Branching a Git y GitHub`
6. Abrí el pull request y contá en dos líneas cómo lo usaste.

Si no estás seguro de en qué sección va, o querés proponer una sección nueva, abrí primero un issue.

## Enlaces caídos

Si encontrás uno que ya no funciona, abrí un issue con el nombre del recurso, o mandá el PR con el enlace nuevo o quitándolo.

## Antes de mandar el PR

Corré `python herramientas/revisar_enlaces.py`. Avisa de enlaces rotos. El mismo chequeo corre solo en cada PR que toca el README y una vez al mes.
