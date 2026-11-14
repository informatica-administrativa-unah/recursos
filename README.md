# Recursos para Informática Administrativa

Esta es la lista de cosas que de verdad nos han servido (o que alguien de la comunidad recomendó y revisamos) para la carrera. Casi todo es gratis y, cuando existe, preferimos la versión en español.

La idea no es juntar enlaces. Cada recurso trae una línea de por qué sirve y un "pruébalo": un ejercicio chico para hacer el mismo día que lo abrís. Si no te da tiempo de hacer el ejercicio, guardalo para después, pero no lo marqués como visto.

Al lado de cada nombre va el idioma: (es) español, (en) inglés. Si el inglés te cuesta, el traductor del navegador ayuda bastante con la documentación técnica.

Las áreas:

1. [Programación](#programación)
2. [Bases de datos y SQL](#bases-de-datos-y-sql)
3. [Análisis y diseño de sistemas](#análisis-y-diseño-de-sistemas)
4. [Redes](#redes)
5. [Web](#web)
6. [Excel y datos](#excel-y-datos)
7. [Git y GitHub](#git-y-github)
8. [Carrera profesional](#carrera-profesional)

¿Tenés uno bueno que no está? Leé [CONTRIBUTING.md](CONTRIBUTING.md) y mandá tu PR.

## Programación

Para la parte de lógica y para no depender solo de lo que se ve en clase.

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [Libros gratis de programación en español](https://github.com/EbookFoundation/free-programming-books/blob/main/books/free-programming-books-es.md) (es) | La lista en español de `free-programming-books`, ordenada por lenguaje. Hay libros de Python, Java, C# y SQL | Elegí un libro del lenguaje que estás llevando y hacé los ejercicios del primer capítulo |
| [Cursos gratis en español](https://github.com/EbookFoundation/free-programming-books/blob/main/courses/free-courses-es.md) (es) | Lo mismo pero con cursos en video | Buscá un curso de algoritmos y mirá la primera clase con el editor abierto |
| [Tutorial oficial de Python](https://docs.python.org/es/3/tutorial/) (es) | Traducido por la comunidad, corto y sin relleno | Hacé un programa que pida tu salario mensual y los meses trabajados, y calcule el décimo cuarto proporcional |
| [`Hello-Python`](https://github.com/mouredev/Hello-Python) de MoureDev (es) | Curso de Python desde cero con código y videos, muy seguido en Latinoamérica | Mirá la clase de condicionales y armá un programa que diga si una nota aprueba con 65 |
| [Retos de programación de MoureDev](https://github.com/mouredev/roadmap-retos-programacion) (es) | Ejercicios semanales con soluciones de la comunidad en muchos lenguajes | Resolvé el reto 00 en el lenguaje de tu clase y compará tu solución con dos de otras personas |
| [Exercism](https://exercism.org/tracks) (en) | Ejercicios por lenguaje con pruebas automáticas y mentoría gratis de voluntarios | Entrá al track de Python o Java y terminá tres ejercicios |
| [TheAlgorithms](https://github.com/TheAlgorithms/Python) (en) | Algoritmos clásicos implementados y comentados, en casi cualquier lenguaje | Leé la búsqueda binaria, cerrá la pestaña y escribila de memoria |
| [`build-your-own-x`](https://github.com/codecrafters-io/build-your-own-x) (en) | Tutoriales para construir desde cero cosas que usás todos los días: una base de datos, un servidor web, git | Elegí uno de la sección "Command Line Tool" y terminalo un fin de semana |
| [Aprendizaje basado en proyectos](https://github.com/practical-tutorials/project-based-learning) (en) | Proyectos guiados ordenados por lenguaje | Elegí uno que se pueda terminar en una tarde y subilo a tu GitHub |
| [CS50x de Harvard](https://cs50.harvard.edu/x/) (en, con subtítulos) | El curso introductorio más famoso de computación, gratis completo | Mirá la semana 0 y hacé el problema en Scratch |
| [OSSU Computer Science](https://github.com/ossu/computer-science) (en) | Un plan de estudios completo de ciencias de la computación con cursos gratis | Compará su lista de cursos con tu plan de estudios y anotá tres temas que la carrera no da |

## Bases de datos y SQL

La materia que más se usa después en el trabajo administrativo.

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [`sql-de-cero-a-avanzado`](https://github.com/informatica-administrativa-unah/sql-de-cero-a-avanzado) (es) | El curso de esta organización: 12 temas con una empresa hondureña de práctica | Corré `python datos/crear_bd.py` y resolvé los ejercicios del tema 02 |
| [Curso de SQL de roadmap.sh](https://roadmap.sh/courses/sql) (en) | Temario ordenado de básico a avanzado. Nuestro curso lo sigue de guía | Leé el temario y marcá qué temas ya viste en clase y cuáles no |
| [`hello-sql`](https://github.com/mouredev/hello-sql) de MoureDev (es) | Fundamentos de SQL y bases relacionales en video, con el código de cada clase | Mirá la clase de JOIN y repetí los ejemplos con nuestra base `empresa.db` |
| [SQL en Khan Academy](https://es.khanacademy.org/computing/computer-programming/sql) (es) | Lecciones cortas con un editor en el navegador, sin instalar nada | Hacé el reto de crear una tabla con tu horario de clases |
| [SQLBolt](https://sqlbolt.com/) (en) | Lecciones interactivas de 5 minutos, cada una con ejercicios | Hacé las primeras cinco lecciones de una sola sentada |
| [DB Browser for SQLite](https://sqlitebrowser.org/) (en) | Programa gratis para abrir y consultar bases SQLite sin usar la terminal | Abrí `empresa.db` del curso y revisá la pestaña de estructura de la base |
| [Documentación de SQLite](https://www.sqlite.org/lang.html) (en) | La referencia oficial de cada sentencia, con diagramas de sintaxis | Buscá la página de `WITH` y compará su ejemplo recursivo con el tema 11 del curso |
| [Referencia de Transact SQL](https://learn.microsoft.com/es-es/sql/t-sql/language-reference) (es) | El SQL de SQL Server, que vas a ver en muchas empresas | Buscá cómo se escribe `TOP` y reescribí una consulta con `LIMIT` del tema 03 |
| [dbdiagram.io](https://dbdiagram.io/) (en) | Diagramas entidad relación escribiendo texto, se exportan como imagen o SQL | Dibujá las tablas `clientes`, `ventas` y `detalle_ventas` con sus relaciones |

## Análisis y diseño de sistemas

Diagramas, casos de uso y cómo se piensa un sistema antes de programarlo.

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [draw.io](https://www.drawio.com/) (es) | Editor de diagramas gratis: UML, flujo, entidad relación, BPMN. Funciona en el navegador o instalado | Hacé el diagrama de casos de uso de un sistema de matrícula con tres actores |
| [PlantUML](https://plantuml.com/es/) (es) | Diagramas UML escritos como texto, así se pueden guardar en git y revisar en un PR | Escribí un diagrama de clases con `Cliente`, `Venta` y `Producto` |
| [Mermaid](https://mermaid.js.org/) (en) | Diagramas en texto que GitHub dibuja solo dentro de un archivo `.md` | Poné un diagrama de flujo en el README de un repo tuyo y mirá cómo se ve en GitHub |
| [Patrones de diseño en Refactoring.Guru](https://refactoring.guru/es/design-patterns) (es) | Explicaciones con dibujos y código de los patrones de diseño clásicos | Leé el patrón Observer y escribí un párrafo de dónde lo usarías en un sistema de inventario |
| [`system-design-primer`](https://github.com/donnemartin/system-design-primer) (en) | Cómo se diseñan sistemas grandes: caché, balanceo de carga, bases replicadas | Leé la parte de escalabilidad y dibujá cómo crecería el sistema de una farmacia con tres sucursales |
| [Papers We Love](https://github.com/papers-we-love/papers-we-love) (en) | Artículos académicos famosos de computación, organizados por tema | En la carpeta `datastores` leé solo el resumen del paper de Dynamo y explicalo en tres oraciones |

## Redes

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [Cisco Networking Academy](https://www.netacad.com/courses/networking-basics) (en, algunos cursos tienen versión en español) | Cursos gratis de redes con certificado de finalización, incluido "Networking Basics" | Inscribite y terminá el primer módulo |
| [Cisco Packet Tracer](https://www.netacad.com/cisco-packet-tracer) (en) | Simulador de redes gratis con tu cuenta de NetAcad | Armá una red con dos PC, un switch y un router, y hacé ping de una PC a la otra |
| [Cómo funciona Internet, en MDN](https://developer.mozilla.org/es/docs/Learn_web_development/Howto/Web_mechanics/How_does_the_Internet_work) (es) | Explicación corta y clara de paquetes, routers y DNS | Explicale a alguien de tu casa en cinco pasos qué pasa cuando abre una página |
| [`what-happens-when`](https://github.com/alex/what-happens-when) (en) | Todo lo que pasa desde que escribís una dirección hasta que carga la página, paso a paso | Leé la parte de DNS y corré `nslookup unah.edu.hn` en tu terminal |
| [Wireshark](https://www.wireshark.org/docs/) (en) | El analizador de tráfico que se usa en la industria, con su guía de usuario | Capturá 30 segundos de tráfico en tu red de casa y filtrá por `dns` |
| [Subnetting Practice](https://subnettingpractice.com/) (en) | Ejercicios de subredes generados al azar con su respuesta | Hacé diez ejercicios sin calculadora antes del examen |

## Web

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [Aprender desarrollo web en MDN](https://developer.mozilla.org/es/docs/Learn_web_development) (es) | La referencia de HTML, CSS y JavaScript que usan los profesionales, con guías para principiantes | Hacé una página HTML con tu horario de clases en una tabla |
| [freeCodeCamp en español](https://www.freecodecamp.org/espanol/learn) (es) | Certificaciones gratis con ejercicios en el navegador | Completá los primeros 20 pasos de Diseño Web Responsivo |
| [Desarrollo web para principiantes de Microsoft](https://github.com/microsoft/Web-Dev-For-Beginners/tree/main/translations/es) (es) | 24 lecciones en 12 semanas, con proyectos | Hacé la lección del terrario y subila a GitHub Pages |
| [100 proyectos de JavaScript de midudev](https://github.com/midudev/javascript-100-proyectos) (es) | Proyectos pequeños con código y video | Elegí uno y cambiale una función |
| [`public-apis`](https://github.com/public-apis/public-apis) (en) | Lista enorme de APIs gratis para practicar | Elegí una API que diga "Auth: No" y mostrá un dato suyo en una página con `fetch` |
| [GitHub Pages](https://pages.github.com/) (en) | Hosting gratis para páginas estáticas desde un repo | Publicá la página de tu horario en `tuusuario.github.io` |
| [`free-for-dev`](https://github.com/ripienaar/free-for-dev) (en) | Servicios con plan gratis para desarrolladores: hosting, bases de datos, correo | Buscá dónde alojar gratis una base PostgreSQL para tu proyecto de clase |

## Excel y datos

En Informática Administrativa te van a pedir Excel en casi cualquier trabajo. Saberlo bien es plata.

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [Centro de aprendizaje de Excel](https://support.microsoft.com/es-es/excel) (es) | Cursos cortos oficiales de Microsoft, de lo básico a tablas dinámicas | Exportá la vista `v_ventas_detalle` del tema 09 a CSV con DB Browser y hacé una tabla dinámica de ventas por sucursal |
| [Función BUSCARX](https://support.microsoft.com/es-es/office/funci%C3%B3n-buscarx-b7fd680e-6d10-43e6-84f9-88eae8bf5929) (es) | La que reemplaza a BUSCARV, con ejemplos | Con la lista de productos, buscá el precio escribiendo solo el nombre |
| [Funciones de Excel por categoría](https://support.microsoft.com/es-es/office/funciones-de-excel-por-categor%C3%ADa-5f91f4e9-7b42-46d2-9bd1-63f26a86c0eb) (es) | Todas las funciones agrupadas, útil cuando no sabés cómo se llama la que necesitás | Encontrá la función que cuenta días hábiles entre dos fechas y usala con dos fechas de este período |
| [Power BI en Microsoft Learn](https://learn.microsoft.com/es-es/training/powerplatform/power-bi) (es) | Rutas gratis para aprender tableros de datos | Hacé el primer módulo y un gráfico de ventas por mes con los datos del curso de SQL |
| [Ciencia de datos para principiantes de Microsoft](https://github.com/microsoft/Data-Science-For-Beginners/blob/main/translations/es/README.md) (es) | 20 lecciones con Python y cuadernos de práctica | Hacé la primera lección y anotá qué parte ya conocías por Excel |
| [Kaggle Learn: Pandas](https://www.kaggle.com/learn/pandas) (en) | Cursos cortos con ejercicios que corren en el navegador | Terminá la primera lección y cargá un CSV propio |
| [Instituto Nacional de Estadística](https://ine.gob.hn/) (es) | Datos oficiales de Honduras | Buscá un indicador que te interese y hacé un gráfico en Excel |
| [`awesome-public-datasets`](https://github.com/awesomedata/awesome-public-datasets) (en) | Conjuntos de datos públicos ordenados por tema | Elegí uno y escribí tres preguntas que se puedan contestar con esos datos |

## Git y GitHub

Lo que más te va a servir para trabajar en equipo y para que te vean el trabajo.

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [Pro Git](https://git-scm.com/book/es/v2) (es) | El libro oficial de Git, gratis y traducido | Leé los capítulos 1 a 3 y creá un repo local con tres commits |
| [Learn Git Branching](https://learngitbranching.js.org/?locale=es_AR) (es) | Juego visual para entender ramas, merge y rebase | Pasá los primeros cuatro niveles de la introducción |
| [`hello-git`](https://github.com/mouredev/hello-git) de MoureDev (es) | Curso de Git y GitHub desde cero, en video | Seguí la clase de ramas con un repo de prueba |
| [Documentación de GitHub](https://docs.github.com/es/get-started/start-your-journey/hello-world) (es) | La guía oficial en español, empezando por "Hola mundo" | Hacé el ejercicio de Hola mundo completo, con rama y PR |
| [`first-contributions`](https://github.com/firstcontributions/first-contributions/blob/main/docs/translations/README.es.md) (es) | Un repo hecho para practicar tu primer pull request de verdad | Agregá tu nombre siguiendo la guía en español |
| [GitHub Skills](https://skills.github.com/) (en) | Cursos interactivos que pasan dentro de un repo tuyo | Hacé el curso "Introduction to GitHub" |
| [GitHub Student Developer Pack](https://education.github.com/pack) (en) | Herramientas pagadas gratis mientras sos estudiante | Solicitalo con tu correo institucional de la UNAH |
| [Plantillas de `.gitignore`](https://github.com/github/gitignore) (en) | Archivos `.gitignore` listos por lenguaje | Copiá la de Python o Java a tu próximo repo de clase |
| [Choose a License](https://choosealicense.com/) (en) | Te ayuda a elegir licencia para tu proyecto | Elegí licencia para tu último proyecto y agregala al repo |

## Carrera profesional

| Recurso | Por qué sirve | Pruébalo |
|---|---|---|
| [roadmap.sh](https://roadmap.sh) (en) | Rutas de aprendizaje por puesto: backend, analista de datos, SQL, DevOps | Abrí la ruta del puesto que te interesa y marcá lo que ya sabés |
| [Coding Interview University](https://github.com/jwasham/coding-interview-university/blob/main/translations/README-es.md) (es) | Plan de estudio para entrevistas técnicas, traducido | Armá tu plan de cuatro semanas con la sección de estructuras de datos |
| [Tech Interview Handbook](https://github.com/yangshun/tech-interview-handbook) (en) | Currículum, entrevistas y negociación de salario, explicado por gente de la industria | Revisá tu currículum con su lista de errores comunes |
| [`awesome-for-beginners`](https://github.com/MunGell/awesome-for-beginners) (en) | Proyectos de código abierto que reciben a principiantes | Buscá un proyecto en un lenguaje que sepás y leé su CONTRIBUTING |
| [Good First Issue](https://goodfirstissue.dev/) (en) | Issues fáciles de proyectos abiertos, filtrados por lenguaje | Elegí un issue, leelo completo y escribí en un papel cómo lo resolverías |
| [Awesome](https://github.com/sindresorhus/awesome) (en) | La lista de listas: hay una lista curada de casi cualquier tema | Buscá la lista de la tecnología que más te guste y guardá tres enlaces |

---

Revisamos los enlaces en noviembre de 2026. Si alguno se cayó, abrí un issue o mandá un PR con el arreglo.
