import sys, unittest
from pathlib import Path
SRC=Path(__file__).resolve().parents[1]/"src"
if str(SRC) not in sys.path: sys.path.insert(0,str(SRC))
from sherlock_runtime import ForecasterOutput,ForecasterRole,HumanMode,PriorState,RuntimeArchitecture,RuntimeInvariantError,RuntimeMetadata,RuntimeSkeleton

class T(unittest.TestCase):
 def test_prior_before_current_evidence(self):
  r=RuntimeSkeleton(RuntimeMetadata("r1","s","rt",human_mode=HumanMode.AUTONOMOUS))
  with self.assertRaises(RuntimeInvariantError): r.add_current_evidence(("ev1",))
 def test_structural_prior_without_fake_base_rate(self):
  p=PriorState(0.4,0.2,0.6,no_defensible_reference_class=True,prior_basis="structural_outside_view"); p.validate(); self.assertEqual(p.base_rate_ids,())
 def test_fake_base_rate_rejected(self):
  with self.assertRaises(ValueError): PriorState(0.4,0.2,0.6,no_defensible_reference_class=True,base_rate_ids=("fake",)).validate()
 def test_delta(self): self.assertAlmostEqual(RuntimeArchitecture().delta_from_prior(prior=PriorState(0.3,0.2,0.45),posterior=0.46),0.16)
 def test_two_forecasters(self):
  r=RuntimeSkeleton(RuntimeMetadata("r2","s","rt")); r.establish_prior(PriorState(0.3,0.2,0.45))
  a=ForecasterOutput(ForecasterRole.OUTSIDE_VIEW_CONSTRAINT,0.35,0.25,0.5,"outside"); b=ForecasterOutput(ForecasterRole.MECHANISM_CHANGE,0.55,0.35,0.7,"mechanism")
  r.set_forecasters(a,b); self.assertTrue(r.ledger.disagreement["requires_reconciliation"])
 def test_public_default(self): self.assertEqual(RuntimeArchitecture().choose_public_comment_mode().value,"standard")
 def test_public_extended(self): self.assertEqual(RuntimeArchitecture().choose_public_comment_mode(large_disagreement=True).value,"extended")
if __name__=="__main__": unittest.main()
