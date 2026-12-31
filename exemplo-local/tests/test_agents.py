import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from agents import run, sender
class T(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(run({"patient":"Ana","request":"agendar consulta"}, False)["result"]["status"], "waiting_gate")
    def test_idempotent(self):
        out=run({"patient":"Ana","request":"agendar consulta"}, True)
        self.assertEqual(out["result"]["status"], "sent")
        self.assertEqual(sender(out["state"], out["draft"], True)["status"], "duplicate_blocked")
if __name__=="__main__": unittest.main()
