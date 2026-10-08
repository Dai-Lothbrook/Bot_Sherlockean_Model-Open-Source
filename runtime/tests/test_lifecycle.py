import sys,unittest
from pathlib import Path
SRC=Path(__file__).resolve().parents[1]/"src"
if str(SRC) not in sys.path:sys.path.insert(0,str(SRC))
from sherlock_runtime.lifecycle import ForecastRunLifecycle,LifecycleError,ReforecastMode,RunStatus
def run():return ForecastRunLifecycle("r1","q1","s","rt","autonomous",retry_ceiling=2)
class T(unittest.TestCase):
 def test_normal(self):
  r=run()
  for s in (RunStatus.RESOLUTION_CHECKED,RunStatus.ROUTED,RunStatus.PRIOR_ESTABLISHED,RunStatus.FORECASTING,RunStatus.SYNTHESIZING,RunStatus.QA,RunStatus.COMPLETED):r.transition(s,reason="ok",trigger="test")
  self.assertEqual(r.status,RunStatus.COMPLETED)
 def test_retry_success(self):
  r=run();r.status=RunStatus.RETRYABLE_FAILURE;r.retry_to(RunStatus.RESEARCHING,reason="retry",trigger="timeout");self.assertEqual(r.retry_count,1)
 def test_retry_ceiling(self):
  r=run();r.status=RunStatus.RETRYABLE_FAILURE;r.retry_count=2
  with self.assertRaises(LifecycleError):r.retry_to(RunStatus.RESEARCHING,reason="x",trigger="x")
 def test_blocked(self):r=run();r.transition(RunStatus.BLOCKED,reason="ambiguous",trigger="resolution");self.assertEqual(r.status,RunStatus.BLOCKED)
 def test_failed(self):r=run();r.transition(RunStatus.FAILED,reason="fatal",trigger="error");self.assertEqual(r.status,RunStatus.FAILED)
 def test_parent_child(self):self.assertEqual(run().create_reforecast(mode=ReforecastMode.LIGHT_REFORECAST,trigger="new").parent_run_id,"r1")
 def test_no_material(self):
  r=run();r.set_active_output("out1");c=r.record_no_material_update(trigger="duplicate");self.assertEqual(c.status,RunStatus.COMPLETED);self.assertEqual(c.active_output_id,"out1")
 def test_light(self):self.assertEqual(run().create_reforecast(mode=ReforecastMode.LIGHT_REFORECAST,trigger="new").reforecast_mode.value,"light_reforecast")
 def test_deep(self):self.assertEqual(run().create_reforecast(mode=ReforecastMode.DEEP_REFORECAST,trigger="regime").reforecast_mode.value,"deep_reforecast")
 def test_output_history(self):r=run();r.set_active_output("o1");r.set_active_output("o2");self.assertIn("o1",r.output_history)
 def test_invalid(self):
  with self.assertRaises(LifecycleError):run().transition(RunStatus.COMPLETED,reason="skip",trigger="bad")
if __name__=="__main__":unittest.main()
