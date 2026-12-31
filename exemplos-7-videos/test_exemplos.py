import unittest
from exemplos import *
class T(unittest.TestCase):
    def test_all(self):
        self.assertEqual(ex1_multiagente_hospital(), ["waiting_gate","sent","duplicate_blocked"])
        self.assertEqual(ex2_trace_falha()[0][1], "erro")
        self.assertTrue(all(ok for _,ok in ex3_harness()))
        self.assertEqual(ex4_arquitetura_agente()["enviar"], "gate")
        self.assertEqual(ex5_confiavel()["status"], "ok")
        self.assertIn("duplicar", ex6_rag())
        self.assertEqual(ex7_tempo_real()[0], "urgente")
if __name__=="__main__": unittest.main()
