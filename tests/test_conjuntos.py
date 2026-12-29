import os
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ["MPLBACKEND"] = "Agg"
import matplotlib.pyplot as plt

class ConjuntosTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).resolve().parents[1] / "Project" / "conjuntos_numericos.py"
        with patch("matplotlib.pyplot.show"):
            cls.resultado = runpy.run_path(str(path))
        plt.close("all")

    def test_uniao(self):
        self.assertEqual(self.resultado["uniao"], {1, 2, 3, 4, 5, 6})

    def test_intersecao(self):
        self.assertEqual(self.resultado["intersecao"], {3, 4})

    def test_diferencas(self):
        self.assertEqual(self.resultado["diferenca_AB"], {1, 2})
        self.assertEqual(self.resultado["diferenca_BA"], {5, 6})

    def test_diferenca_simetrica(self):
        self.assertEqual(self.resultado["simetrica"], {1, 2, 5, 6})
