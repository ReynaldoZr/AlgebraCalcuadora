"""Estudia la pertenencia al espacio generado con un parámetro en b.

Tema: condiciones de consistencia por reducción exacta. Equipo responsable: Grupo 9.
"""

from fractions import Fraction

from modulos.eliminacion import completar_reducida, reducir
from modulos.modulo_sistemas import resolver_sistema
from modulos.procedimientos import Calculo, Paso
from modulos.validaciones import validar_matriz


def entrada_parametro(valor):
    """Lee un racional o una letra con signo en una celda de b."""
    texto = str(valor).strip().replace('−', '-')
    letra = texto.lstrip('+-')
    if letra.isascii() and letra.isalpha() and len(letra) == 1 and texto in (letra, '+' + letra, '-' + letra):
        return texto
    try:
        return Fraction(texto)
    except (ValueError, ZeroDivisionError):
        raise ValueError('En b escribe un número, una fracción o una letra como h.') from None


def expresion(constante, terminos):
    """Escribe una suma exacta de términos con signo y sin coeficientes unitarios."""
    partes = [str(constante)] if constante else []
    for coef, nombre in terminos:
        if coef:
            magnitud = (str(abs(coef)) if abs(coef) != 1 else '') + nombre
            partes.append((' - ' if coef < 0 else ' + ') + magnitud if partes
                          else ('-' if coef < 0 else '') + magnitud)
    return ''.join(partes) or '0'


def paso_simbolico(paso, n, letra):
    """Muestra la matriz aumentada juntando las dos partes del lado derecho."""
    filas = tuple(tuple(f[:n]) + ('│', expresion(f[n], [(f[n+1], letra)])) for f in paso.matriz)
    return Paso(paso.titulo, paso.detalle or 'Cada columna de A corresponde a un vector.', formulas=filas)


def combinacion_parametro(a, b):
    """Reduce [A | constante | coeficiente] aplicando a b las mismas operaciones."""
    m, n = validar_matriz(a)
    if len(b) != m:
        raise ValueError('El vector b debe tener tantas filas como A.')
    b = [entrada_parametro(v) for v in b]
    letras = {v[-1] for v in b if isinstance(v, str)}
    if len(letras) > 1:
        raise ValueError('Usa el mismo parámetro en todo el vector b.')
    letra = next(iter(letras), 'h')
    aumentada = [fila + ([0, -1 if v.startswith('-') else 1] if isinstance(v, str) else [v, 0])
                 for fila, v in zip(a, b)]
    reduccion = reducir(aumentada, columnas_pivote=n)
    pasos = [paso_simbolico(p, n, letra) for p in reduccion.pasos]

    candidatos = set()
    imposible = False
    for i, fila in enumerate(reduccion.matriz[len(reduccion.pivotes):], len(reduccion.pivotes) + 1):
        constante, coef = fila[-2:]
        condicion = expresion(constante, [(coef, letra)])
        if coef:
            valor = -constante / coef
            candidatos.add(valor)
            detalle = f'0 = {condicion} exige {letra} = {valor}.'
        else:
            imposible |= constante != 0
            detalle = f'0 = {constante}: ' + ('contradicción.' if constante else 'se cumple siempre.')
        pasos.append(Paso(f'Condición de la fila {i}', detalle))
    if imposible or len(candidatos) > 1:
        resumen = 'Ningún valor permitido. Las condiciones son incompatibles. El vector no pertenece al conjunto generado.'
        return Calculo(None, tuple(pasos + [Paso('Conclusión', resumen)]), dict(resumen=resumen))

    operaciones = []
    reducida = completar_reducida(reduccion.matriz, reduccion.pivotes, operaciones, n)
    pasos.extend(paso_simbolico(p, n, letra) for p in operaciones)
    unico = bool(candidatos)
    valor = next(iter(candidatos), Fraction(0))
    objetivo = [f[n] + valor*f[n+1] for f in aumentada]
    solucion = resolver_sistema(a, objetivo, 'jordan')
    if not solucion.datos['verificado']:
        raise ArithmeticError('La combinación no reproduce el vector objetivo.')
    lineas = [f'{letra} = {valor}' if unico else f'Todos los valores reales de {letra}.',
              'El vector pertenece al conjunto generado. ' + ('Infinitas soluciones (consistente indeterminado).'
              if solucion.datos['libres'] else 'Solución única (consistente determinado).')]
    libres = solucion.datos['libres']
    nombres = ['t' if len(libres) == 1 and letra != 't' else f't{k+1}' for k in range(len(libres))]
    for j, particular in enumerate(solucion.valor):
        pendiente = reducida[reduccion.pivotes.index(j)][-1] if j in reduccion.pivotes else 0
        terminos = [] if unico else [(pendiente, letra)]
        terminos.extend((base[j], t) for base, t in zip(solucion.datos['base'], nombres))
        lineas.append(f'x{j+1} = {expresion(particular, terminos)}')
    ejemplo = ' + '.join(f'({x})v{i}' for i, x in enumerate(solucion.valor, 1))
    comprobacion = f'Para {letra} = {valor}: {ejemplo} = (' + ', '.join(map(str, objetivo)) + ').'
    lineas.append(comprobacion)
    if unico:
        lineas.append(f'Si {letra} ≠ {valor}, el sistema no tiene solución y el vector no pertenece al conjunto generado.')
    pasos.extend([Paso('Solución general', '\n'.join(lineas[:-1] if unico else lineas)),
                  Paso('Comprobación en los vectores originales', comprobacion)])
    return Calculo(valor if unico else None, tuple(pasos), dict(resumen='\n'.join(lineas), verificado=True))
