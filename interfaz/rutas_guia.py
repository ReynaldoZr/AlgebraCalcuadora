"""Mapa de rutas en la calculadora para los ejercicios 1 al 131 de la guía.

Tema: orientación rápida por número de ejercicio sin precargar datos del problema.
Elaboración: equipo del proyecto
"""

RUTAS_EJERCICIOS = (
    (1, 7, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Captura A (3×3) y b (3×1). Revisa la clasificación (única, infinitas o sin solución).'),
    (8, 11, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Cambia Matriz A a 2×2 y Matriz b a 2×1; en 10 y 11 la solución es la intersección.'),
    (12, 15, 'forma_escalonada', 'Temas → Sistemas → Clasificar y reducir una matriz', 'Ajusta el tamaño de A según la matriz e identifica si es escalonada, reducida y sus pivotes.'),
    (16, 27, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Ajusta A (m×n) y b (m×1). Revisa variables básicas, libres y solución paramétrica.'),
    (28, 30, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Plantea Ax = b en papel cuidando los ceros faltantes y verifica la solución en Gauss-Jordan.'),
    (31, 33, 'multiplicar', 'Temas → Matrices → Producto · AB', 'Captura A (3×3) y el vector v en B (3×1) para calcular Av.'),
    (34, 34, 'v_suma', 'Temas → Vectores → Suma de vectores / Escalar / Resta', 'Para u+v usa Suma de vectores; para u−2v usa Escalar por vector (k=2) y luego Resta de vectores.'),
    (35, 35, 'combinacion', 'Temas → Vectores → Combinación lineal', 'Coloca las columnas de la matriz en A y el vector b en B.'),
    (36, 37, 'independencia', 'Temas → Vectores → Independencia lineal', 'Captura los vectores como columnas en A para verificar dependencia lineal.'),
    (38, 38, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Escribe la ecuación vectorial como sistema Ax = b y resuelve con Gauss-Jordan.'),
    (39, 42, 'combinacion', 'Temas → Vectores → Combinación lineal', 'Coloca los vectores en las columnas de A y el vector objetivo en B.'),
    (43, 43, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Tiene parámetro simbólico h: reduce en papel hasta la última fila para despejar h.'),
    (44, 48, 'independencia', 'Temas → Vectores → Independencia lineal', 'Coloca los vectores (o coeficientes del polinomio en 46) como columnas de A.'),
    (49, 49, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Ingresa los dos planos en A (2×3) y b=[0, 9] para hallar la recta de intersección.'),
    (50, 60, 'jordan', 'Temas → Sistemas → Gauss-Jordan', 'Plantea primero las variables y ecuaciones en hoja; luego resuelve el sistema en Gauss-Jordan.'),
    (61, 63, 'prop_distributividad', 'Temas → Propiedades → A(B+C) = AB+AC', 'Ingresa A (2×2), u en B (2×1) y v en C (2×1).'),
    (64, 65, 'escalar', 'Temas → Matrices → Escalar · kA → Resta · A−B → Producto · AB', 'Encadena con "Copiar o usar matriz": primero Escalar (5/3 o 1/2), luego Resta y al final Producto AB.'),
    (66, 67, 'prop_transpuesta_suma', 'Temas → Propiedades → (A+B)ᵀ = Aᵀ+Bᵀ / (kA)ᵀ = kAᵀ', 'Usa Transpuesta de suma (66) o Transpuesta de escalar (67, con r=−2 o r=3).'),
    (68, 68, 'transponer', 'Temas → Matrices → Transpuesta · Aᵀ → Producto · AB → Resta · A−B', 'Calcula Aᵀ, luego AB y Bᵀ, y al final resta ambos resultados.'),
    (69, 74, 'det_reduccion', 'Temas → Determinantes → Determinante por reducción', 'Ajusta el tamaño (3×3 en 69; 4×4 en 70–74). En 69 también puedes usar Sarrus o Cofactores.'),
    (75, 75, 'det_reduccion', 'Temas → Determinantes → Determinante por reducción', 'Coloca v1, v2, v3 en A (3×3); si det(A) ≠ 0, son independientes.'),
    (76, 76, 'prop_det_producto', 'Temas → Propiedades → det(AB) = det(A)·det(B)', 'Ingresa A y B (3×3) para comprobar la propiedad.'),
    (77, 79, 'inv_jordan', 'Temas → Inversas → Inversa por Gauss-Jordan', 'Ingresa A; en el 78 puedes revisar primero su determinante.'),
    (80, 85, 'inv_adjunta', 'Temas → Inversas → Inversa por adjunta', 'Calcula det(A), menores, cofactores, adjunta y A⁻¹ exacta.'),
    (86, 89, 'inv_jordan', 'Temas → Inversas → Inversa por Gauss-Jordan', 'Cambia A a 5×5; opcionalmente revisa primero det(A) en Determinantes por reducción.'),
    (90, 95, 'cramer', 'Temas → Sistemas → Regla de Cramer', 'Captura A (2×2 en 90–92; 3×3 en 93–95) y b (2×1 o 3×1).'),
    (96, 100, 'lu_factores', 'Temas → LU → Usar L y U dadas', 'Captura L, U, A (3×3) y b (3×1) exactamente como vienen en la guía.'),
    (101, 105, 'num_bases', 'Temas → Numéricos → Representación en base 2 y base 10', 'Elige modo "Descomponer en la base indicada", escribe el número y la base (2 o 10).'),
    (106, 106, 'num_propagacion', 'Temas → Numéricos → Propagación del error', 'Captura f(x)=x^3, x=2.5 y Δx=0.01.'),
    (107, 107, 'num_errores', 'Temas → Numéricos → Error absoluto, relativo y porcentual', 'Evalúa por separado puente (10000, 9999) y remache (10, 9).'),
    (108, 108, 'num_maclaurin', 'Temas → Numéricos → Serie de Maclaurin para exp(x)', 'Ingresa x=0.5, verdadero=1.648721 y ε=0.05.'),
    (109, 116, 'num_biseccion', 'Temas → Numéricos → Bisección y contraste con SciPy', 'Usa criterio "porcentual", parada "Solo tolerancia del error" y captura [a, b] y tolerancia.'),
    (117, 125, 'num_newton', 'Temas → Numéricos → Newton-Raphson · raíces de funciones', 'Captura f(x), x₀ y pulsa "Calcular f\'(xᵢ) automáticamente" (o escribe f\'(x)).'),
    (126, 126, 'num_gauss_seidel', 'Temas → Numéricos → Gauss-Seidel · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
    (127, 127, 'num_jacobi', 'Temas → Numéricos → Jacobi · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
    (128, 128, 'num_gauss_seidel', 'Temas → Numéricos → Gauss-Seidel · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
    (129, 129, 'num_jacobi', 'Temas → Numéricos → Jacobi · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
    (130, 130, 'num_gauss_seidel', 'Temas → Numéricos → Gauss-Seidel · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
    (131, 131, 'num_jacobi', 'Temas → Numéricos → Jacobi · sistemas iterativos', 'Error "Porcentual por variable", inicial "0, 0, 0", reordenar "no".'),
)


def buscar_ruta_ejercicio(numero_texto):
    """Devuelve la ruta en la calculadora y una nota breve para el ejercicio 1..131."""
    texto = str(numero_texto or '').strip()
    if not texto:
        raise ValueError('Escribe un número de ejercicio entre 1 y 131.')
    try:
        numero = int(texto)
    except ValueError:
        raise ValueError('El número de ejercicio debe ser un entero entre 1 y 131.') from None
    if not 1 <= numero <= 131:
        raise ValueError('Solo hay rutas registradas del ejercicio 1 al 131.')
    for inicio, fin, clave, ruta, nota in RUTAS_EJERCICIOS:
        if inicio <= numero <= fin:
            return {'numero': numero, 'clave': clave, 'ruta': ruta, 'nota': nota}
    raise ValueError(f'No se encontró ruta para el ejercicio {numero}.')
