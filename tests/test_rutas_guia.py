"""Pruebas unitarias para el buscador de rutas por número de ejercicio (1-131).

Tema: cobertura completa de los 131 ejercicios y enlace con el controlador Qt.
Elaboración: equipo del proyecto
"""

import os
from pathlib import Path
import tempfile
import unittest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtWidgets import QApplication

from interfaz.biblioteca import Biblioteca
from interfaz.metodos_numericos import METODOS_NUMERICOS
from interfaz.qt.catalogo import CATALOGO
from interfaz.qt.controlador import Controlador
from interfaz.rutas_guia import buscar_ruta_ejercicio


class TestRutasGuia(unittest.TestCase):
    """Comprueba que todos los ejercicios del 1 al 131 tengan una ruta válida."""

    def test_todos_los_ejercicios_tienen_ruta_y_clave_valida(self):
        """Verifica cobertura continua 1..131 y existencia de cada clave en la app."""
        for numero in range(1, 132):
            info = buscar_ruta_ejercicio(str(numero))
            self.assertEqual(info['numero'], numero)
            self.assertTrue(info['ruta'])
            self.assertTrue(info['clave'] in CATALOGO or info['clave'] in METODOS_NUMERICOS)

    def test_rechaza_fuera_de_rango_o_no_numerico(self):
        """Devuelve ValueError claro para entradas vacías, texto o fuera de 1..131."""
        for invalido in ('', 'abc', '0', '-5', '132'):
            with self.assertRaises(ValueError):
                buscar_ruta_ejercicio(invalido)

    def test_controlador_buscar_ruta(self):
        """El controlador responde con mapa válido y permite navegar a la clave."""
        app = QApplication.instance() or QApplication([])
        self.assertIsNotNone(app)
        with tempfile.TemporaryDirectory() as tmp:
            controlador = Controlador(Biblioteca(Path(tmp) / 'bib.json'))
            res = controlador.buscarRutaEjercicio('64')
            self.assertTrue(res['ok'])
            self.assertIn('Matrices', res['ruta'])
            controlador.seleccionar(res['clave'])
            self.assertEqual(controlador.sesion.clave, res['clave'])
            err = controlador.buscarRutaEjercicio('999')
            self.assertFalse(err['ok'])
            self.assertTrue(err['mensaje'])


if __name__ == '__main__':
    unittest.main()
