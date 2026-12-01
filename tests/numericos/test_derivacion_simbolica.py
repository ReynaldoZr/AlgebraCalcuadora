"""Pruebas unitarias para la derivación simbólica y el botón automático en Newton-Raphson.

Tema: derivación de polinomios, funciones trascendentes y enlace con el controlador Qt.
Elaboración: equipo del proyecto
"""

import os
from pathlib import Path
import tempfile
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtWidgets import QApplication

from interfaz.biblioteca import Biblioteca
from interfaz.qt.controlador import Controlador
from modulos.numericos.derivacion_simbolica import derivar_expresion
from modulos.numericos.funciones import crear_funcion


class TestDerivacionSimbolica(unittest.TestCase):
    """Comprueba la exactitud de derivar_expresion frente a valores conocidos."""

    def test_polinomio_y_constantes(self):
        """Deriva polinomios con potencias y constantes exactamente."""
        df = crear_funcion(derivar_expresion('x^3 - 2*x + 5'))
        self.assertAlmostEqual(df(2.0), 10.0, places=10)
        self.assertAlmostEqual(df(0.0), -2.0, places=10)

    def test_exponencial_y_trigonometricas(self):
        """Deriva funciones trascendentes aplicando regla de la cadena."""
        df_exp = crear_funcion(derivar_expresion('exp(-x) - x'))
        self.assertAlmostEqual(df_exp(0.0), -2.0, places=10)
        df_trig = crear_funcion(derivar_expresion('sin(2*x) + cos(x)'))
        self.assertAlmostEqual(df_trig(0.5), 2.0 * crear_funcion('cos(2*x)')(0.5) - crear_funcion('sin(x)')(0.5), places=10)

    def test_producto_cociente_y_raiz(self):
        """Deriva productos, cocientes y raíces cuadradas."""
        df_prod = crear_funcion(derivar_expresion('x*exp(x)'))
        self.assertAlmostEqual(df_prod(1.0), 2.0 * crear_funcion('exp(x)')(1.0), places=10)
        df_coc = crear_funcion(derivar_expresion('(x^2 + 1)/(x + 1)'))
        self.assertAlmostEqual(df_coc(1.0), 0.5, places=10)
        df_sqrt = crear_funcion(derivar_expresion('sqrt(x^2 + 3)'))
        self.assertAlmostEqual(df_sqrt(1.0), 0.5, places=10)

    def test_rechaza_vacio_o_invalido(self):
        """Rechaza cadenas vacías o sintaxis no permitida."""
        with self.assertRaises(ValueError):
            derivar_expresion('')
        with self.assertRaises(ValueError):
            derivar_expresion('import os')

    def test_controlador_calcula_derivada_newton(self):
        """El botón automático rellena el campo derivada y permite calcular."""
        app = QApplication.instance() or QApplication([])
        self.assertIsNotNone(app)
        with tempfile.TemporaryDirectory() as tmp:
            controlador = Controlador(Biblioteca(Path(tmp) / 'bib.json'))
            controlador.seleccionar('num_newton')
            controlador.editarCampo('funcion', 'x^3 - 2*x + 2')
            controlador.editarCampo('x0', '-1.5')
            controlador.calcularDerivadaNewton()
            self.assertEqual(controlador.sesion.parametros['modo_derivada'], 'analitica')
            df = crear_funcion(controlador.sesion.parametros['derivada'])
            self.assertAlmostEqual(df(2.0), 10.0, places=10)


if __name__ == '__main__':
    unittest.main()
