import json
import tempfile
import unittest
from pathlib import Path
from trend_alpha import freeze, evaluate, score

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT/'examples/demo_candidates.csv'
OUT = ROOT/'examples/demo_outcomes.csv'

class TestPilot(unittest.TestCase):
    def test_score(self):
        self.assertAlmostEqual(score(dict(china_recent_7d=100,china_prior_7d=20,local_sellers=1)),80/60)
    def test_demo_and_overwrite(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'r.json'; b=freeze(DEMO,p,True)['body']
            self.assertEqual(b['trend_ids'],['A','B']); self.assertEqual(b['baseline_ids'],['C','D'])
            with self.assertRaises(FileExistsError): freeze(DEMO,p,True)
            result=evaluate(p,OUT); self.assertEqual(result['difference'],1); self.assertTrue(result['pilot_gate_met'])
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'r.json'; freeze(DEMO,p,True)
            data=json.loads(p.read_text()); data['body']['trend_ids']=['C','D']; p.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,'hash mismatch'): evaluate(p,OUT)
    def test_missing(self):
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)/'r.json'; freeze(DEMO,p,True)
            missing=Path(td)/'out.csv'; missing.write_text('\n'.join(line for line in OUT.read_text().splitlines() if not line.startswith('A,'))+'\n')
            r=evaluate(p,missing); self.assertIsNone(r['difference']); self.assertFalse(r['pilot_gate_met']); self.assertEqual(r['trend']['missing'],1)
    def test_live_rejects_demo_size(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(ValueError,'100'): freeze(DEMO,Path(td)/'r.json')

if __name__=='__main__': unittest.main()
