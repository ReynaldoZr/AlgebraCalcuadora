# Historial de cambios

## Sin publicar

- Vectores incorpora combinación lineal con parámetro, reducción exacta, condiciones y comprobación. El buscador dirige el ejercicio 43 al nuevo método.

- Newton muestra en la vista previa qué revisar cuando falla una entrada o el método se detiene sin converger.

- La gráfica de Newton abre en la última iteración y permite saltar a la primera o a la última.

- Las expresiones numéricas admiten coeficientes junto a x, como `3x^2` en la derivada manual.

- Newton-Raphson abre con derivada automática por diferencias centrales. El selector permite escribir la derivada analítica o ajustar el paso de la derivada numérica.

## v1.0.0 · 25 de noviembre de 2026

Lanzamiento del Cuaderno de Álgebra con selector de propiedades, entrada de sistemas por pegado, regla de Cramer, verificación LU y criterios de parada para los ejercicios de la guía.

### Identificación v0.9.0 · 2026-11-21

- Reynaldo elige versión 0.9 para el avance integrado: `main.VERSION` y título Qt muestran v0.9.0. No se crea una release pública.
- Se descartan las interacciones restantes de #23–#30 y se cierran como no planificadas. Se conservan las funciones ya implementadas y las reglas de futuras ampliaciones.

- Revisión del PR #46: causas de no convergencia y guardado visibles, pasos completos de Newton sin sustituir cifras ni reinterpretar títulos, zoom en coordenadas logarítmicas y panel ampliado correcto, tablas largas con scroll. Paleta oscura negro/morado aprobada por Reynaldo el 21/11/2026. #23–#30 conservan pendientes de interacción; alcance en `docs/GRAFICAS_INTERACTIVAS.md`.

- Issues #23 a #30 (Gráficas interactivas en Qt y renderizador compartido):
  - #23: vista apilada de bisección (función arriba, error abajo), selección de fila y reproducción manual cada 2 s, ampliación por panel, zoom, restablecimiento y separación de criterio intervalo frente a porcentual.
  - #24 y #25: gráficas individuales de Jacobi y Gauss-Seidel con línea de tolerancia `ε`, escala logarítmica segura sin `log(0)`, selección de fila con vector, marcador distinto y aviso de relajación `λ` / orden.
  - #26: comparador Jacobi/Gauss-Seidel con longitudes reales (sin rellenar ni truncar), alternancia de curvas mediante casillas y recorrido sincronizado.
  - #27 y #28: propagación enfocada alrededor de `x` y `x+Δx` con tangente lineal y corte en muestras de dominio inválido; simulación de redondeo frente a truncamiento con etiquetas finales sin solapamiento y alternancia de curvas.
  - #29 y #30: barras agrupadas por variable (`x₁…xₙ`) comparando `Float propio` y `NumPy` frente a `Fraction`; mapa de calor `n×n` dinámico para inversas con mayor desviación resaltada y escala logarítmica opcional segura.

- Issues #37 y #38: conexión real de la vista previa breve, todos los pasos y tabla completa de Newton. Figura con tangente seleccionable sin recalcular, cambio/residuo en ejes separados, comparación opcional con bisección vigente de la misma función, contraste por tema y PNG. Casos iniciales, fallos y límites gráficos explícitos; pruebas de integración. Guía en `docs/NEWTON_PASOS_Y_GRAFICAS.md`.

- Issue #36: Newton se conecta al catálogo de Numéricos, formulario Qt/Tk y consola. Entradas de ejercicio vacías, ejemplos explícitos, modo analítico/numérico, h condicional y tolerancias separadas. Resumen de convergencia/fallo, guardado y reutilización del escalar sin cambiar el diseño. Guía en `docs/NEWTON_FORMULARIO.md`; su recorrido específico se conecta en #37 y #38.

- Issue #35: Horner extendido para polinomio/derivada, proveedores para Newton y deflación con cociente, resto y aceptación explícita. Conserva términos ausentes y coeficientes originales; pruebas de reconstrucción, referencia NumPy y límites reales. No busca todas las raíces ni modifica la interfaz. Contrato en `docs/HORNER_Y_DEFLACION.md`.
- Issue #34: diferencias propias hacia adelante y central, con pasos/muestras, proveedor callable para Newton, validación de h y dominio por punto y avisos de cancelación/subdesbordamiento. Módulo numérico independiente de la interfaz; ejemplos y límites en `docs/DERIVADAS_NUMERICAS.md`. La conexión final requiere #33 y #36–#38.
- Issue #33: núcleo propio de Newton-Raphson con tabla, registros, pasos y causas de parada. Verifica residuo con tolerancia independiente, distingue ciclo/estancamiento y admite derivadas pequeñas con corrección finita. Contraste opcional SciPy y pruebas de adaptadores reales. La conexión al menú sigue en #36–#38; contrato en `docs/NEWTON_NUCLEO.md`.

- Resultados iterativos y preparación parcial de Newton (#32, #36, #37 y #38, asignadas a Roberto):
  - #32: tarjeta de resultados iterativos (`ResultadoIterativo.qml` y `resumen_iterativo_estructurado`) con tabla dinámica `x₁…xₙ`, etiqueta «Referencia para comparar», redondeo solo visual con notación científica para errores pequeños, resumen de residuo separado y sección desplegable «Ver detalles técnicos» con precisión completa.
  - #36, #37 y #38 (Programa 9 · Provisional): adaptador de formulario y resumen (`interfaz/numericos/newton_adaptador.py`), presentador de vista previa, pasos y tabla completa (`interfaz/numericos/newton_presentacion.py`) y constructor de gráficas con tangente, error, residuo y comparación opcional con bisección (`interfaz/numericos/newton_graficas.py`), probados de forma independiente mediante fixtures del contrato #33.

- Referencia #32 ajustada por Reynaldo: conservar el diseño actual y reorganizar únicamente el contenido del resumen de resultados. Se añade una base renderizada y una maqueta v2; los bocetos anteriores quedan como historial, sin autorizar cambios generales de estilo.

- Revisión del PR #39: tabla limitada a Jacobi/Gauss-Seidel (#32), conservando los demás resúmenes y la paleta aprobada. Precisión visual ampliada cuando oculta diferencias; causas de fallo y relajación visibles. Pruebas Qt de tamaño mínimo y detalles sin controlar la pantalla.
- Estado histórico del PR #39: Newton todavía no tenía opción activa en el menú; #36–#38 eran preparación parcial. La derivada numérica se inyecta desde el futuro módulo #34; no se calcula en la interfaz. Residuo y error se dibujan en ejes distintos; no se compara cota absoluta con error porcentual. Pendientes en `docs/NEWTON_PROVISIONAL.md`.

- Referencias de la issue #32 para Roberto: tarjeta de resultados más sencilla, con aproximaciones y referencia en tabla, residuo explicado y detalles técnicos separados. Se conserva una maqueta de la tarjeta y otra dentro de la ventana completa; no se implementa el cambio.

- Planificación de mejoras de gráficas: referencias visuales para bisección, Jacobi, Gauss-Seidel, su comparador, propagación, redondeo/truncamiento, sistemas e inversas. Son propuestas para futuras issues, sin cambios en el comportamiento de la calculadora.
- Avance parcial de #23: puntos y etiquetas de las raíces de bisección en rojo oscuro para el tema claro y ámbar para el oscuro. Se conservan curva, cálculo y datos. La interacción ampliada de #23 sigue pendiente.
- Guía de estudio del avance de Newton en `docs/GUIA_EXPOSICION_NEWTON.md`: orden de lectura, funciones principales, ejemplos y límites para la exposición.

- CI y guías actualizadas para trabajar únicamente en Windows con Python 3.11 y 3.13, por indicación de Reynaldo. Se retiran los trabajos de Linux y sus requisitos de integración, conservando las dos comprobaciones obligatorias de Windows y las demás protecciones. Reynaldo confirma que el PDF y los demás materiales del Programa 8 ya están listos y autoriza cerrar su seguimiento.

- Revisión final del PR #20: el reordenamiento usa caminos aumentantes en lugar de enumerar permutaciones; Jacobi también expone esa opción y la conserva al guardar. El comparador muestra el motivo real de parada de cada método y la relajación no promete convergencia por dominancia. Se añaden pruebas de estos casos. Nueva paleta de Roberto aprobada expresamente por Reynaldo: verde salvia/crema en claro y azul profundo en oscuro.

- Issues #15 y #16. Se implementa `gauss_seidel` (con soporte opcional de relajación `0 < λ < 2`), `reordenar_ecuaciones` (conservando A y B originales para el residuo y la referencia) y `comparar_iterativos` en `modulos/numericos/iterativos.py`. Se integran Gauss-Seidel y el comparador Jacobi vs Gauss-Seidel en consola, Qt y Tk con tablas completas sin truncar ni rellenar, gráfica comparativa de error, referencia NumPy y guardado en Biblioteca.

- Avance local de #16. Jacobi se conecta a consola, Qt y Tk con datos vacíos al abrir, ejemplos explícitos, tabla completa, residuo, contraste NumPy, gráfica de error y biblioteca. La comparación con Gauss-Seidel depende de #15. Se corrige la serialización de los datos aproximados en los pasos de Jacobi para poder guardar el ejercicio.

- Issue #13. Bisección conserva las raíces de ambos extremos en el resumen, los pasos y la gráfica. La referencia SciPy se obtiene al calcular. Los casos sin iteraciones usan una gráfica de función completa. Se identifica el valor principal que guarda el atajo de resultado.

- Programa 8 definitivo. Jacobi informa residuo final y crecimiento del error, y admite igualdad con la tolerancia. Se actualizan reglas y pruebas para el permiso de Pandas/SymPy dentro de la unidad numérica, junto con la fecha y las evidencias de entrega.

- Issue #14. Núcleo de Jacobi con validación de A, B, X₀ y criterios de parada, dominancia diagonal por filas, tabla completa y protección ante valores no finitos. Incluye pruebas de soluciones conocidas y errores de entrada. Guía en docs/JACOBI.md.

- La tabla y el listado de pasos ocupan el mismo espacio en Qt. En Tk, los procedimientos largos usan tarjetas separadas dentro del área desplazable, conservando todas las fórmulas.

- «Guardar resultado» conserva la salida del cálculo. «Cargar guardado» permite elegir la matriz o el campo numérico donde reutilizarla.

- «Cargar ejercicio» abre la lista de ejercicios guardados desde la calculadora. Las copias creadas en Biblioteca quedan preseleccionadas al abrir la lista.

- En Guardados, «Copiar ejercicio» crea una copia independiente con nombre propio y la selecciona para abrirla.

- La vista previa de f(x) y el desarrollo muestran exponentes enteros en superíndice. Las tarjetas de pasos tienen más espacio vertical. En «Todos los pasos», «Mostrar tabla» usa toda el área del desarrollo y «Volver a los pasos» recupera la lista.

- Migración local autorizada a PySide6 + Qt Quick/QML: inicio por temas, tres tarjetas, edición de matrices, teclado, sesiones por método, cálculo en trabajador, pasos completos y tabla, reloj de dos segundos, Biblioteca compatible, PDF y gráficas. gui.py abre Qt; gui_tk.py conserva la interfaz anterior. Se reutiliza el núcleo sin modificar biseccion.py ni otros algoritmos; dependencias y pruebas Qt separadas. Sin publicación.

- Interfaz numérica: teclado básico para f(x) con cursor, selección y Deshacer; casillas vacías de matrices visibles, ayuda pertinente a cada método y primer paso visible al calcular. Al cambiar de método se retira el resultado anterior; al editar se identifica como desactualizado. Sin modificar biseccion.py ni los algoritmos.

- Bisección: líneas cortas, bloques separados y comentarios breves para facilitar la exposición desde IntelliJ; sin cambios en el cálculo.

- Comentarios breves en los bloques principales de bisección para orientar su explicación: validación, extremos, repetición, cambio de signo y condiciones de parada. Sin cambios en el código ejecutable.

- Ajuste local solicitado: formularios inicialmente vacíos y ejemplos solo por acción explícita; Limpiar vacía datos y escalar sin precargar otro ejercicio. Recorrido fijo de 2 segundos; explicaciones esenciales en la previa y aclaraciones sencillas con fórmulas y matrices completas en Todos los pasos. Sin cambios de diseño o algoritmos matemáticos.

- Diseño combinado aprobado: inicio con tarjetas por unidades y todos los temas actuales, menú Temas plegable sin comprimir las matrices y Biblioteca desde la cabecera. Las sesiones y los pasos se conservan al navegar. Operaciones en un selector; dimensiones detrás de Cambiar y herramientas secundarias en ⋯. Comentarios breves y guía de navegación. Trabajo local en feat/inicio-temas-local, sin publicar.

- Semana 12 local: bisección con tabla, predicción, criterios separados y contraste SciPy; errores, propagación con derivada numérica y referencia racional cuando es aplicable; simulación de truncamiento/redondeo, épsilon/overflow/underflow, bases y estabilidad. Comparación de inversas/sistemas con Fraction, float propio y NumPy, residuos y condición; ejemplos de Hilbert y gráficas Matplotlib bajo demanda.
- Nuevo tema Numéricos y opción 8 de consola, conservando tarjetas y navegación. Biblioteca formato 2 para parámetros aproximados, compatible con registros exactos anteriores; historial y PDF conservan todo el procedimiento sin fingir matrices exactas. Entorno .venv, requisitos, configuración de IntelliJ y guía de código con comentarios esenciales. PySide6/Qt Quick se registra como preferencia futura, sin migración actual. Sin subir rama ni publicar versión.

- Atajo «Guardar resultado…» en la tarjeta de respuesta de Matrices y los demás temas. Usa la misma biblioteca, nombre/símbolo/notas y numeración, sin abrir Guardados ni modificar entradas; se conservan Usar como A/B y la reutilización. Se deshabilita si el resultado está desactualizado o no es matricial. Barra de temas con símbolos matemáticos y cuadrícula 3×3 para Matrices, conservando selección y paleta.

- Biblioteca local en nueva pestaña Guardados: matrices y ejercicios completos con símbolos por operación, nombres automáticos numerados, nombre/símbolo personalizados, notas, búsqueda, recuperación, reutilización entre temas y eliminación confirmada. Persistencia JSON exacta fuera del repositorio con escritura atómica y protección del original ante errores.
- Historial persistente de los últimos cien cálculos válidos, promoción a guardado permanente sin duplicar al abrir, ejemplos por caso, ayudas breves y copiar/pegar matrices como una edición deshacible. Exportación PDF A4 de texto con todos los pasos, sin dependencias externas. Se conservan las tarjetas y el diseño existentes; semana 12 continúa fuera y no se publica la rama.

- Ampliación local de tareas 1 a 6: reducción exacta compartida; Gauss/Gauss-Jordan con clasificación y solución general verificada; operaciones vectoriales, combinación e independencia con relación no trivial; determinantes por cofactores, Sarrus y reducción; inversas por Jordan/adjunta; LU rectangular sin permutación y solución Ax=b. Añadidas 21 comprobaciones de propiedades con ambos miembros y diagnóstico «No aplicable».
- Acceso desde consola y barra lateral, catálogo compartido, ejemplos y procedimientos completos con matrices aumentadas. Se conserva la distribución original de tres tarjetas y únicamente las vistas Calculadora/Todos los pasos; sin pestañas anidadas. Semana 12 y sus bibliotecas quedan fuera. Sin publicación ni cambio de versión.

- Corrección local: Limpiar y Deshacer conservan la operación seleccionada. Si se recupera un cálculo de otra operación, se marca como anterior hasta recalcular. Todos los pasos dibuja las fórmulas de cada etapa y desarrolla el denominador común y la simplificación de sumas fraccionarias del producto; el recorrido breve no se amplía.

- Producto matricial local: validación m×n por n×p y algoritmo propio de tres bucles, opción 6 de consola y Producto · AB en la ventana. Recorrido de fila/columna y pares, productos intermedios, suma y guardado, con fracciones exactas, Deshacer y reutilización. Escalar, transpuesta y producto quedan preparados localmente para revisión de la issue #2, sin publicar una versión.

- Transpuesta local como parte de issue #2: algoritmo propio con listas, opción 5 de consola y opción Aᵀ en la interfaz. Panel de intercambio de tamaños, origen A[j,i] y destino R[i,j] señalados; etapas Identificar/Ubicar/Guardar, reutilización, Deshacer y desarrollo completo. B y k se conservan y no participan. Producto matricial aún pendiente.

- Mejora local del recorrido: etiquetas de origen y destino, bordes activos, etapas de identificación/operación/simplificación/guardado y tres segundos por etapa. El resultado parcial se revela al guardar cada celda, con navegación reversible. Desarrollo completo con productos de numeradores/denominadores e instrucciones explícitas.
- Cambio entre Calculadora y Todos los pasos con desvanecimiento breve de una vista preparada, sin ver la construcción de tarjetas; capa y temporizador cancelables al navegar, editar y cerrar. La ventana principal conserva su opacidad.

- En preparación local (parte de issue #2): producto por escalar con algoritmo propio, entrada exacta y validaciones; opción 4 de consola y tarjeta k en lugar de B en la ventana. Vista previa, desarrollo completo, reproducción y Deshacer adaptados a kA. Transpuesta y producto matricial se añaden en esta misma rama.
- Interfaz anterior integrada en main por Roberto mediante PR #10; issue #8 cerrada. Esta integración no crea una release ni cambia la versión publicada.

- Diseño local aprobado: fondo azul oscuro, acentos lavanda, icono cuadrado de Matrices, fracciones apiladas y alternativa clara. Vista previa breve y pestaña amplia con todo el desarrollo, desplazamiento y aviso de cálculo anterior.
- Recorrido con Anterior, Reproducir/Pausar, Siguiente y Reiniciar, intervalo fijo de tres segundos sin selector y cancelación al editar. Deshacer conserva hasta 50 estados locales, incluidos limpieza y último cálculo.
- PR #9 cerrado sin integrar; el usuario autorizó subir la nueva propuesta como PR abierto para revisión humana. No se cambia la versión publicada ni se incorpora un servidor web; integración y publicación siguen pendientes de decisión humana.
- Interfaz gráfica opcional con Tkinter/ttk: matrices editables de hasta 10x10, suma/resta, procedimiento y teoremas, ejemplo y reutilización de resultados.
- Lectura numérica y presentación compartidas entre consola y ventana; se conservan los algoritmos y la versión publicados.
- Pruebas con widgets reales y pantalla virtual para la CI de Linux; la falta de pantalla/Tk no puede omitir silenciosamente las pruebas gráficas en CI.
- Instrucciones de colaboración y colaboración: issue, rama, comprobaciones y PR abierto; integración y publicación reservadas a decisión humana. Guía paso a paso y plantilla de PR actualizadas.

## v0.1.0 — 2026-11-03

- Menú de consola y módulo de matrices con cabecera ASCII y opción 0 de teoremas.
- Entrada validada de matrices rectangulares, enteros, fracciones y decimales exactos.
- Suma y resta mediante funciones propias; procedimiento por posición.
- Reutilización del último resultado mientras la aplicación permanece abierta.
- Ejemplos, pruebas matemáticas y recorridos de consola.
- Comprobaciones de estructura, plantillas de issue y PR y flujo de integración continua.
- Guías de organización, restricciones por unidad y ampliación progresiva.

Primera entrega funcional. Publicación identificada por la etiqueta v0.1.0; integración mediante PR #5. Las siguientes correcciones compatibles usarán v0.1.1, v0.1.2, etc.
