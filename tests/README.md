# Tests

Repository-level checks for schemas, synthetic examples and profiles:

```bash
pip install jsonschema pyyaml
python -m unittest discover -s tests -v
```

Package tests live with their packages: `information_engine/tests/` and `runtime/tests/` (see the root README for commands).
