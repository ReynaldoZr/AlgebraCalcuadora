"""Comprueba la consistencia paramétrica y la integración del ejercicio 43.

Tema: vectores y reducción exacta. Equipo responsable: Grupo 9.
"""

import unittest
from fractions import Fraction

from interfaz.biblioteca import validar_registro
from interfaz.qt.sesion import Sesion
from interfaz.rutas_guia import buscar_ruta_ejercicio
from modulos.combinacion_parametro import combinacion_parametro


class ParametroTest(unittest.TestCase):
    """Verifica condiciones únicas, universales e incompatibles."""

    def test_guia_y_sesion(self):
        """La ruta carga el ejemplo y conserva el símbolo en historial y deshacer."""
        sesion = Sesion(buscar_ruta_ejercicio('43')['clave'])
        sesion.cargar_ejemplo()
        sesion.calcular()
        self.assertEqual(sesion.presentacion.calculo.valor, 5)
        for linea in ('x1 = 1 - 7t', 'x2 = -1 + 2t', 'x3 = t', '(-4, 3, 5)'):
            self.assertIn(linea, sesion.presentacion.resumen)
        registro = sesion.registro()
        validar_registro(registro)
        self.assertEqual(registro['entradas']['b'][-1], ['h'])
        sesion.limpiar()
        sesion.deshacer()
        self.assertEqual(sesion.registro('resultado')['valor'], '5')

    def test_varias_condiciones(self):
        """Dos condiciones admiten el mismo racional o se contradicen."""
        a = [[1], [1], [1]]
        mitad = Fraction(1, 2)
        self.assertEqual(combinacion_parametro(a, ['q', mitad, mitad]).valor, mitad)
        self.assertIn('Ningún valor', combinacion_parametro(a, ['q', mitad, 1]).datos['resumen'])
        self.assertIn('Ningún valor', combinacion_parametro([[1], [0]], ['h', 2]).datos['resumen'])

    def test_todos_y_validacion(self):
        """Incluye intercambio, fracción, parámetro con signo y variable libre."""
        salida = combinacion_parametro([[0, 2, 0], [1, 0, 1]], ['-q', 3]).datos['resumen']
        for texto in ('Todos los valores', 'x1 = 3 - t', 'x2 = -1/2q', 'x3 = t'):
            self.assertIn(texto, salida)
        for b in (['q', 'h'], ['h', '1/0'], ['h']):
            with self.assertRaises(ValueError):
                combinacion_parametro([[1], [1]], b)
