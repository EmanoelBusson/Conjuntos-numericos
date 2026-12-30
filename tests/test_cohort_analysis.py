import unittest
from cohort_analysis import analisar_coortes

class CohortAnalysisTests(unittest.TestCase):
    def test_deduplicacao_e_contagens(self):
        r = analisar_coortes([1, 1, 2, 3], [2, 3, 4, 4])
        self.assertEqual(r, {"anterior": 3, "atual": 3, "retidos": 2, "novos": 1,
                             "perdidos": 1, "taxa_retencao": 2 / 3})
    def test_base_anterior_vazia(self):
        r = analisar_coortes([], [1])
        self.assertIsNone(r["taxa_retencao"])
        self.assertEqual(r["novos"], 1)
    def test_atual_vazia(self):
        r = analisar_coortes([1, 2], [])
        self.assertEqual(r["perdidos"], 2)
        self.assertEqual(r["taxa_retencao"], 0)
    def test_coortes_iguais(self):
        self.assertEqual(analisar_coortes([1], [1])["taxa_retencao"], 1)
