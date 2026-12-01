"""Adapta el formulario y el resumen de Newton-Raphson al contrato de #33 (Issue #36).

Tema: entradas vacías, validación de derivada analítica/numérica y resumen sin datos falsos.
Elaboración: equipo del proyecto
"""

from dataclasses import dataclass

from modulos.numericos.funciones import crear_funcion, formato, numero_finito

CRITERIOS_NEWTON = ('absoluto', 'porcentual')
DERIVADA_AUTOMATICA = 'automática'
MODOS_DERIVADA = (DERIVADA_AUTOMATICA, 'analitica', 'numerica')


@dataclass(frozen=True)
class CampoNewton:
    """Describe etiqueta y valor inicial de un campo del formulario de Newton."""

    clave: str
    etiqueta: str
    defecto: str


CAMPOS_NEWTON = {
    'funcion': CampoNewton('funcion', 'f(x)', ''),
    'x0': CampoNewton('x0', 'Valor inicial x₀', ''),
    'modo_derivada': CampoNewton('modo_derivada', 'Derivada', DERIVADA_AUTOMATICA),
    'derivada': CampoNewton('derivada', "f'(x)", ''),
    'h': CampoNewton('h', 'Paso h (derivada numérica)', ''),
    'criterio': CampoNewton('criterio', 'Criterio de error', 'absoluto'),
    'tolerancia': CampoNewton('tolerancia', 'Tolerancia del cambio (en x o %)', '0.0001'),
    'tolerancia_f': CampoNewton('tolerancia_f', 'Tolerancia del residuo |f(x)|', '1e-8'),
    'maximo': CampoNewton('maximo', 'Máximo de iteraciones', '200'),
}


def parametros_defecto_newton():
    """Devuelve ajustes de cálculo por defecto para Newton-Raphson."""
    return {k: v.defecto for k, v in CAMPOS_NEWTON.items()}


def parametros_vacios_newton():
    """Mantiene ajustes de tolerancia y método, dejando vacíos los datos del ejercicio."""
    datos = parametros_defecto_newton()
    for campo in ('funcion', 'x0', 'derivada', 'h'):
        datos[campo] = ''
    return datos


def ejemplo_newton(caso='exp(-x)-x'):
    """Devuelve parámetros de ejemplo solo cuando la persona lo solicita."""
    casos = {
        'exp(-x)-x': dict(
            funcion='exp(-x)-x',
            x0='0',
            modo_derivada='analitica',
            derivada='-exp(-x)-1',
            h='',
            criterio='absoluto',
            tolerancia='0.0001',
            tolerancia_f='1e-8',
            maximo='50',
        ),
        'Ciclo cúbico': dict(
            funcion='x^3-2*x+2',
            x0='0',
            modo_derivada='analitica',
            derivada='3*x^2-2',
            h='',
            criterio='absoluto',
            tolerancia='1e-6',
            tolerancia_f='1e-8',
            maximo='20',
        ),
        'Salto x^10-1': dict(
            funcion='x^10-1',
            x0='0.5',
            modo_derivada='analitica',
            derivada='10*x^9',
            h='',
            criterio='absoluto',
            tolerancia='1e-6',
            tolerancia_f='1e-8',
            maximo='50',
        ),
    }
    if caso not in casos:
        raise ValueError('El ejemplo solicitado no pertenece a Newton-Raphson.')
    return dict(casos[caso])


def _leer_expresion_newton(texto, campo, ejemplo):
    """Prepara la expresión e indica cómo corregir errores comunes del campo."""
    if not texto:
        raise ValueError(f'{campo} está vacío. Escribe la expresión, por ejemplo {ejemplo}.')
    if '=' in texto:
        raise ValueError(
            f'{campo} contiene un signo igual. Escribe solo la expresión, sin su nombre. '
            'Si la ecuación tiene un término a la derecha, pásalo a la izquierda antes de ingresarla.'
        )
    try:
        return crear_funcion(texto)
    except ValueError as error:
        raise ValueError(
            f'Revisa {campo}. {error} Comprueba signos y paréntesis. '
            f'Usa un formato como {ejemplo} y conserva los datos de tu ejercicio.'
        ) from None


def _leer_numero_newton(valor, campo, ejemplo, positivo=False):
    """Valida un número del formulario con un ejemplo del formato admitido."""
    try:
        numero = numero_finito(valor, campo)
    except ValueError as error:
        raise ValueError(f'{error} Escribe un valor como {ejemplo}, con punto decimal si hace falta.') from None
    if positivo and numero <= 0:
        raise ValueError(f'{campo} debe ser mayor que cero. Usa el valor del ejercicio en un formato como {ejemplo}.')
    return numero


def validar_entrada_newton(parametros, proveedor_derivada=None):
    """Valida campos del formulario antes de invocar el núcleo de Newton."""
    p = parametros
    funcion_txt = str(p.get('funcion', '')).strip()
    # 1. Convertimos el texto validado en una función que recibe x.
    funcion = _leer_expresion_newton(funcion_txt, 'Función f(x)', 'x^3-x-2')
    x0 = _leer_numero_newton(p.get('x0', ''), 'Valor inicial x₀', '1.5')

    modo = str(p.get('modo_derivada', 'analitica')).strip().lower()
    if modo == 'automatica':
        modo = DERIVADA_AUTOMATICA
    if modo not in MODOS_DERIVADA:
        raise ValueError('Elige derivada automática, analitica o numerica.')

    # 2. Usamos la derivada escrita o preparamos una aproximación central.
    if modo == 'analitica':
        deriv_txt = str(p.get('derivada', '')).strip()
        if not deriv_txt:
            raise ValueError("Escribe la derivada analítica f'(x) o elige derivada automática.")
        derivada = _leer_expresion_newton(deriv_txt, "Derivada f'(x)", '3x^2-1')
    else:
        # El modo automático usa el paso central habitual de la calculadora.
        paso = '1e-5' if modo == DERIVADA_AUTOMATICA else p.get('h', '')
        h = _leer_numero_newton(paso, 'Paso h', '1e-5', positivo=True)
        if x0 + h == x0 or x0 - h == x0:
            raise ValueError(
                'El paso h es demasiado pequeño para este x₀. '
                'Si el enunciado lo permite, elige derivada numérica y prueba un h mayor.'
            )
        # El cálculo se delega al módulo numérico; la interfaz no deriva la función.
        if proveedor_derivada is None:
            from modulos.numericos.derivadas import crear_derivada
            proveedor_derivada = crear_derivada
        derivada = proveedor_derivada(funcion, h)
        if not callable(derivada):
            raise ValueError('El proveedor debe devolver una función de derivada.')

    criterio = str(p.get('criterio', 'absoluto')).strip().lower()
    if criterio not in CRITERIOS_NEWTON:
        raise ValueError('El criterio debe ser "absoluto" o "porcentual".')

    # 3. El margen positivo permite detenernos con la precisión solicitada.
    tolerancia = _leer_numero_newton(
        p.get('tolerancia', ''), 'Tolerancia del cambio', '0.01' if criterio == 'porcentual' else '0.001',
        positivo=True,
    )
    tolerancia_f = _leer_numero_newton(
        p.get('tolerancia_f', '1e-8'), 'Tolerancia del residuo', '1e-8', positivo=True,
    )

    try:
        maximo = int(str(p.get('maximo', '')).strip())
    except ValueError:
        raise ValueError('Máximo de iteraciones: escribe un entero, por ejemplo 20.') from None
    if not 1 <= maximo <= 10000:
        raise ValueError('Máximo de iteraciones: usa el límite del ejercicio entre 1 y 10000.')

    return dict(
        funcion=funcion,
        derivada=derivada,
        x0=x0,
        tolerancia=tolerancia,
        max_iteraciones=maximo,
        criterio=criterio,
        tolerancia_f=tolerancia_f,
    )


def diagnostico_newton(calculo, parametros):
    """Explica la parada y sugiere qué revisar sin cambiar el ejercicio."""
    if calculo.datos.get('convergio'):
        return ''
    motivo = calculo.datos['motivo']
    if 'derivada es cero' in motivo:
        consejo = (
            "Comprueba que f'(x) corresponda a f(x). Si la pendiente es cero y el ejercicio lo permite, "
            'prueba otro valor inicial.'
        )
    elif 'ciclo de dos puntos' in motivo:
        consejo = 'Las aproximaciones se repiten. Si puedes elegir x₀, prueba uno más cerca de la raíz que buscas.'
    elif 'estancamiento' in motivo.casefold():
        consejo = 'Revisa la derivada, el valor inicial y las tolerancias que indica el ejercicio.'
    elif 'iteraciones' in motivo and 'tolerancia' in motivo:
        if parametros.get('parada') == 'Iteraciones fijas':
            consejo = 'Compara el último error con la tolerancia pedida y comprueba el punto inicial y la derivada.'
        else:
            consejo = (
                'Revisa qué criterio falta en la tabla. Comprueba las tolerancias del enunciado '
                'y aumenta el máximo solo si el ejercicio lo permite.'
            )
    elif 'paso h' in motivo.casefold() or 'derivada en sus puntos' in motivo:
        consejo = 'Revisa el dominio alrededor del punto. Prueba f′(x) manual o ajusta h si el ejercicio lo permite.'
    elif 'evaluar' in motivo.casefold():
        consejo = 'Revisa la expresión del aviso y el dominio en el valor indicado. Por ejemplo, log(x) exige x > 0.'
    else:
        consejo = 'Revisa la función, la derivada y el punto inicial. Comprueba signos y paréntesis con el enunciado.'
    return f'{motivo}\n{consejo}'


def resumen_newton(calculo):
    """Genera un resumen breve y claro sin llamar valor real a referencias aproximadas."""
    d = calculo.datos
    convergio = bool(d.get('convergio'))
    unidad = '%' if d.get('criterio') == 'porcentual' else '(cambio absoluto)'
    raiz_txt = formato(calculo.valor) if calculo.valor is not None else 'No disponible'
    etiqueta = 'Raíz aproximada' if convergio else 'Última aproximación'
    residuo_txt = formato(d.get('residuo'))
    estado = 'Convergió' if convergio else 'No convergió'
    return (
        f'{etiqueta}: {raiz_txt}\n'
        f'Estado: {estado} · Iteraciones: {d.get("iteraciones", len(d.get("filas", ())))}\n'
        f'Motivo: {d.get("motivo", "")}\n'
        f'Criterio: {d.get("criterio", "absoluto")} {unidad} · Tolerancia: {formato(d.get("tolerancia"))}\n'
        f'Comprobación |f(x)| (residuo): {residuo_txt}\n'
        f'Tolerancia del residuo: {formato(d.get("tolerancia_f"))}'
    )


def ejecutar_newton_adaptador(parametros, solver=None, proveedor_derivada=None):
    """Valida entradas y ejecuta Newton usando un solver inyectado o el núcleo de #33."""
    # 4. Enviamos al núcleo los datos ya revisados y la opción de parada.
    args = validar_entrada_newton(parametros, proveedor_derivada)
    if solver is None:
        from modulos.numericos.newton import resolver_newton
        solver = resolver_newton
    return solver(
        args['funcion'],
        args['derivada'],
        args['x0'],
        args['tolerancia'],
        args['max_iteraciones'],
        criterio=args['criterio'],
        tolerancia_f=args['tolerancia_f'],
        **({'solo_error': True} if parametros.get('parada') == 'Solo tolerancia del error' else {}),
        **({'iteraciones_fijas': True} if parametros.get('parada') == 'Iteraciones fijas' else {}),
    )
