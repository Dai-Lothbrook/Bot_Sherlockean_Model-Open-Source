import sys,unittest
from pathlib import Path
SRC=Path(__file__).resolve().parents[1]/"src"; ROOT=Path(__file__).resolve().parents[1]
if str(SRC) not in sys.path: sys.path.insert(0,str(SRC))
from sherlock_runtime.registry import RegistryValidationError,load_yaml,validate_model_registry,validate_tool_registry
class T(unittest.TestCase):
 def test_current(self):
  self.assertTrue(validate_model_registry(load_yaml(ROOT/"models/model_registry.yaml")).entries)
  self.assertTrue(validate_tool_registry(load_yaml(ROOT/"tools/tool_registry.yaml")).entries)
 def test_unique(self):
  with self.assertRaises(RegistryValidationError): validate_tool_registry({"tools":[{"id":"x","type":"t","enabled":True,"status":"stable","capabilities":[],"intended_use":"x","limitations":[],"required_env_vars":[],"experimental":False},{"id":"x","type":"t","enabled":True,"status":"stable","capabilities":[],"intended_use":"x","limitations":[],"required_env_vars":[],"experimental":False}]})
 def test_disabled(self):
  with self.assertRaises(RegistryValidationError): validate_tool_registry(load_yaml(ROOT/"tools/tool_registry.yaml")).get("jev",enabled_only=True)
 def test_optional(self):
  self.assertEqual(validate_tool_registry({"tools":[{"id":"m","type":"t","enabled":True,"status":"stable","capabilities":[],"intended_use":"x","limitations":[],"required_env_vars":[],"experimental":False}]}).get("m").id,"m")
 def test_env_names(self):
  txt=repr((load_yaml(ROOT/"models/model_registry.yaml"),load_yaml(ROOT/"tools/tool_registry.yaml"))); self.assertIn("ASKNEWS_API_KEY",txt); self.assertNotIn("sk-",txt)
 def test_fallback(self):
  with self.assertRaises(RegistryValidationError): validate_tool_registry({"tools":[{"id":"a","type":"t","enabled":True,"status":"stable","capabilities":[],"intended_use":"x","limitations":[],"required_env_vars":[],"fallback":"z","experimental":False}]})
 def test_status(self):
  r=validate_tool_registry(load_yaml(ROOT/"tools/tool_registry.yaml")); self.assertEqual(r.get("asknews").status,"stable"); self.assertEqual(r.get("graphiti").status,"experimental")
if __name__=="__main__": unittest.main()
