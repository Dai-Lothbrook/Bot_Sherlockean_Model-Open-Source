import sys,unittest
from pathlib import Path
SRC=Path(__file__).resolve().parents[1]/"src"
if str(SRC) not in sys.path:sys.path.insert(0,str(SRC))
from sherlock_runtime.routing import RoutingError,RoutingInput,RuntimeAction,RuntimeRoutingPolicy
from sherlock_runtime.runtime_types import DepthPolicy,HumanMode,QuestionFormat
class T(unittest.TestCase):
 def test_formats(self):
  for f in (QuestionFormat.BINARY,QuestionFormat.NUMERIC,QuestionFormat.MULTIPLE_CHOICE): self.assertEqual(RuntimeRoutingPolicy().plan(RoutingInput(f,True)).next_action,RuntimeAction.ESTABLISH_PRIOR)
 def test_depths(self):
  p=RuntimeRoutingPolicy(); self.assertEqual(p.choose_depth(RoutingInput(QuestionFormat.BINARY,True)),DepthPolicy.MINIMAL); self.assertEqual(p.choose_depth(RoutingInput(QuestionFormat.BINARY,True,complexity=2,domain_risk=2,information_environment_risk=2,strategic_importance=2)),DepthPolicy.STANDARD); self.assertEqual(p.choose_depth(RoutingInput(QuestionFormat.BINARY,True,complexity=3,domain_risk=3,information_environment_risk=3,strategic_importance=3)),DepthPolicy.DEEP)
 def test_fallback(self): self.assertEqual(RuntimeRoutingPolicy().select_component(component_id="asknews",available_ids=("tavily",),fallback_id="tavily"),"tavily")
 def test_no_research(self): self.assertEqual(RuntimeRoutingPolicy().plan(RoutingInput(QuestionFormat.BINARY,True,prior_established=True,current_information_needed=False,evidence_sufficient=True)).next_action,RuntimeAction.SYNTHESIZE)
 def test_human(self): self.assertEqual(RuntimeRoutingPolicy().plan(RoutingInput(QuestionFormat.BINARY,True,resolution_ambiguity=True)).human_mode,HumanMode.HUMAN_REVIEW)
 def test_disagreement(self):
  p=RuntimeRoutingPolicy().plan(RoutingInput(QuestionFormat.BINARY,True,prior_established=True,current_information_needed=False,evidence_sufficient=True,forecaster_a_probability=.3,forecaster_b_probability=.55)); self.assertEqual(p.next_action,RuntimeAction.RECONCILE); self.assertTrue(p.disagreement_category_required)
 def test_jev(self):
  p=RuntimeRoutingPolicy(jev_selector=lambda _: "jev"); s=RoutingInput(QuestionFormat.BINARY,True)
  self.assertEqual(p.plan(s,use_jev=False).tool_router_mode,"native"); self.assertEqual(p.plan(s,use_jev=True).tool_router_mode,"jev")
 def test_unavailable(self):
  with self.assertRaises(RoutingError): RuntimeRoutingPolicy().select_component(component_id="x",available_ids=())
 def test_hard_prior(self):
  p=RuntimeRoutingPolicy().plan(RoutingInput(QuestionFormat.BINARY,True,current_information_needed=True)); self.assertEqual(p.next_action,RuntimeAction.ESTABLISH_PRIOR); self.assertEqual(p.decisions[0].decision_class.value,"hard_rule")
 def test_resolution_block(self): self.assertEqual(RuntimeRoutingPolicy().plan(RoutingInput(QuestionFormat.BINARY,False)).next_action,RuntimeAction.BLOCK)
if __name__=="__main__":unittest.main()
