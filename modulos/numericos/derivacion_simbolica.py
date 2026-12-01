"""Calcula derivadas simbólicas de expresiones matemáticas en x.

Tema: apoyo automático para f'(x) en Newton-Raphson sin dependencias externas.
Elaboración: equipo del proyecto
"""

import ast

from modulos.numericos.funciones import normalizar_expresion, validar_nodo


def _const(valor):
    """Construye un nodo constante entero cuando el valor es exacto."""
    if isinstance(valor, bool):
        raise ValueError('Valor constante inválido.')
    if abs(valor - round(valor)) < 1e-12 and abs(valor) < 1e12:
        return ast.Constant(int(round(valor)))
    return ast.Constant(float(valor))


def _es_num(nodo, objetivo=None):
    """Indica si el nodo es constante numérica y opcionalmente coincide con un valor."""
    if not isinstance(nodo, ast.Constant) or not isinstance(nodo.value, (int, float)):
        return False
    return True if objetivo is None else abs(nodo.value - objetivo) < 1e-12


def _contiene_x(nodo):
    """Comprueba si la subexpresión depende de la variable x."""
    return any(isinstance(n, ast.Name) and n.id == 'x' for n in ast.walk(nodo))


def _neg(nodo):
    """Niega una expresión simplificando signos dobles y el cero."""
    if _es_num(nodo, 0):
        return _const(0)
    if isinstance(nodo, ast.Constant):
        return _const(-nodo.value)
    if isinstance(nodo, ast.UnaryOp) and isinstance(nodo.op, ast.USub):
        return nodo.operand
    return ast.UnaryOp(ast.USub(), nodo)


def _simplificar_binaria(op, izq, der):
    """Aplica identidades algebraicas básicas sobre una operación binaria."""
    if isinstance(op, ast.Add):
        if _es_num(izq, 0):
            return der
        if _es_num(der, 0):
            return izq
        if _es_num(izq) and _es_num(der):
            return _const(izq.value + der.value)
        if isinstance(der, ast.UnaryOp) and isinstance(der.op, ast.USub):
            return _simplificar(ast.BinOp(izq, ast.Sub(), der.operand))
    elif isinstance(op, ast.Sub):
        if _es_num(der, 0):
            return izq
        if _es_num(izq, 0):
            return _neg(der)
        if _es_num(izq) and _es_num(der):
            return _const(izq.value - der.value)
    elif isinstance(op, ast.Mult):
        if _es_num(izq, 0) or _es_num(der, 0):
            return _const(0)
        if _es_num(izq, 1):
            return der
        if _es_num(der, 1):
            return izq
        if _es_num(izq, -1):
            return _neg(der)
        if _es_num(der, -1):
            return _neg(izq)
        if _es_num(izq) and _es_num(der):
            return _const(izq.value * der.value)
    elif isinstance(op, ast.Div):
        if _es_num(izq, 0):
            return _const(0)
        if _es_num(der, 1):
            return izq
        if _es_num(der, -1):
            return _neg(izq)
    elif isinstance(op, ast.Pow):
        if _es_num(der, 0):
            return _const(1)
        if _es_num(der, 1):
            return izq
        if _es_num(izq, 0):
            return _const(0)
        if _es_num(izq, 1):
            return _const(1)
    return ast.BinOp(izq, op, der)


def _simplificar(nodo):
    """Reduce recursivamente nodos triviales para obtener una derivada legible."""
    if isinstance(nodo, (ast.Constant, ast.Name)):
        return nodo
    if isinstance(nodo, ast.UnaryOp):
        op_simpl = _simplificar(nodo.operand)
        return _neg(op_simpl) if isinstance(nodo.op, ast.USub) else op_simpl
    if isinstance(nodo, ast.Call):
        return ast.Call(nodo.func, [_simplificar(nodo.args[0])], [])
    if isinstance(nodo, ast.BinOp):
        return _simplificar_binaria(nodo.op, _simplificar(nodo.left), _simplificar(nodo.right))
    return nodo


def _derivar_llamada(nombre, arg, d_arg):
    """Deriva funciones elementales aplicando la regla de la cadena."""
    llamada = lambda fn, a: ast.Call(ast.Name(fn, ast.Load()), [a], [])
    mult = lambda a, b: ast.BinOp(a, ast.Mult(), b)
    div = lambda a, b: ast.BinOp(a, ast.Div(), b)
    pot = lambda a, b: ast.BinOp(a, ast.Pow(), b)

    if nombre in ('sin', 'sen'):
        base = llamada('cos', arg)
    elif nombre == 'cos':
        base = _neg(llamada('sin', arg))
    elif nombre == 'tan':
        base = div(_const(1), pot(llamada('cos', arg), _const(2)))
    elif nombre == 'exp':
        base = llamada('exp', arg)
    elif nombre in ('ln', 'log'):
        return div(d_arg, arg)
    elif nombre == 'log10':
        return div(d_arg, mult(arg, llamada('ln', _const(10))))
    elif nombre == 'sqrt':
        return div(d_arg, mult(_const(2), llamada('sqrt', arg)))
    elif nombre == 'abs':
        base = div(arg, llamada('abs', arg))
    else:
        raise ValueError(f'No se puede derivar simbólicamente la función {nombre}.')
    return mult(base, d_arg)


def _derivar_potencia(base, exp, d_base, d_exp):
    """Deriva potencias con exponente constante, base constante o ambos variables."""
    mult = lambda a, b: ast.BinOp(a, ast.Mult(), b)
    pot = lambda a, b: ast.BinOp(a, ast.Pow(), b)
    ln = lambda a: ast.Call(ast.Name('ln', ast.Load()), [a], [])
    if not _contiene_x(exp):
        nuevo_exp = _simplificar(ast.BinOp(exp, ast.Sub(), _const(1)))
        return mult(mult(exp, pot(base, nuevo_exp)), d_base)
    if not _contiene_x(base):
        return mult(mult(pot(base, exp), ln(base)), d_exp)
    termino = ast.BinOp(mult(d_exp, ln(base)), ast.Add(), ast.BinOp(mult(exp, d_base), ast.Div(), base))
    return mult(pot(base, exp), termino)


def _derivar_nodo(nodo):
    """Calcula el árbol simbólico de la derivada respecto a x."""
    if isinstance(nodo, ast.Constant):
        return _const(0)
    if isinstance(nodo, ast.Name):
        return _const(1 if nodo.id == 'x' else 0)
    if isinstance(nodo, ast.UnaryOp):
        d_op = _derivar_nodo(nodo.operand)
        return _neg(d_op) if isinstance(nodo.op, ast.USub) else d_op
    if isinstance(nodo, ast.Call):
        arg = nodo.args[0]
        return _derivar_llamada(nodo.func.id, arg, _derivar_nodo(arg))
    if isinstance(nodo, ast.BinOp):
        u, v = nodo.left, nodo.right
        du, dv = _derivar_nodo(u), _derivar_nodo(v)
        if isinstance(nodo.op, (ast.Add, ast.Sub)):
            return ast.BinOp(du, nodo.op, dv)
        if isinstance(nodo.op, ast.Mult):
            return ast.BinOp(ast.BinOp(du, ast.Mult(), v), ast.Add(), ast.BinOp(u, ast.Mult(), dv))
        if isinstance(nodo.op, ast.Div):
            num = ast.BinOp(ast.BinOp(du, ast.Mult(), v), ast.Sub(), ast.BinOp(u, ast.Mult(), dv))
            return ast.BinOp(num, ast.Div(), ast.BinOp(v, ast.Pow(), _const(2)))
        if isinstance(nodo.op, ast.Pow):
            return _derivar_potencia(u, v, du, dv)
    raise ValueError('No se pudo derivar simbólicamente esta expresión.')


def _formatear(nodo, precedencia=0):
    """Convierte el árbol simplificado en texto matemático legible con '^'."""
    if isinstance(nodo, ast.Constant):
        return f'{nodo.value:g}' if isinstance(nodo.value, float) else str(nodo.value)
    if isinstance(nodo, ast.Name):
        return nodo.id
    if isinstance(nodo, ast.Call):
        return f'{nodo.func.id}({_formatear(nodo.args[0], 0)})'
    if isinstance(nodo, ast.UnaryOp):
        texto = f'-{_formatear(nodo.operand, 3)}' if isinstance(nodo.op, ast.USub) else _formatear(nodo.operand, precedencia)
        return f'({texto})' if precedencia >= 2 else texto
    op = nodo.op
    if isinstance(op, ast.Add):
        texto = f'{_formatear(nodo.left, 1)} + {_formatear(nodo.right, 1)}'
        return f'({texto})' if precedencia > 1 else texto
    if isinstance(op, ast.Sub):
        texto = f'{_formatear(nodo.left, 1)} - {_formatear(nodo.right, 2)}'
        return f'({texto})' if precedencia > 1 else texto
    if isinstance(op, ast.Mult):
        texto = f'{_formatear(nodo.left, 2)}*{_formatear(nodo.right, 2)}'
        return f'({texto})' if precedencia > 2 else texto
    if isinstance(op, ast.Div):
        texto = f'{_formatear(nodo.left, 2)}/{_formatear(nodo.right, 3)}'
        return f'({texto})' if precedencia > 2 else texto
    texto = f'{_formatear(nodo.left, 5)}^{_formatear(nodo.right, 4)}'
    return f'({texto})' if precedencia > 4 else texto


def derivar_expresion(texto):
    """Devuelve la derivada simbólica f'(x) como texto compatible con crear_funcion."""
    if not isinstance(texto, str) or not texto.strip() or len(texto) > 300:
        raise ValueError('Escribe una función f(x) de hasta 300 caracteres.')
    try:
        arbol = ast.parse(normalizar_expresion(texto), mode='eval')
    except (SyntaxError, RecursionError):
        raise ValueError('La expresión f(x) no tiene una sintaxis matemática válida.') from None
    validar_nodo(arbol.body)
    derivada = _simplificar(_derivar_nodo(arbol.body))
    return _formatear(derivada)
