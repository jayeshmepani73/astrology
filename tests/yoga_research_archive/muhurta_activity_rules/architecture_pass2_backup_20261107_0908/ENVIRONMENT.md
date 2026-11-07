# Reproducible validation environment

Actual interpreter: `/workspace/.venv-muhurta-schema/bin/python`
Python: 3.13.5; jsonschema: 4.26.0 (Draft 2020-12). Full dependency pins are in requirements.txt. System python3 does not have jsonschema installed; do not assume it does.

Run from any directory:

```sh
/workspace/.venv-muhurta-schema/bin/python /workspace/research/muhurta_activity_rules/architecture/validate.py
```

To recreate independently, using an available Python with venv support:

```sh
python3 -m venv /workspace/.venv-muhurta-pass2
/workspace/.venv-muhurta-pass2/bin/python -m pip install -r /workspace/research/muhurta_activity_rules/architecture/requirements.txt
/workspace/.venv-muhurta-pass2/bin/python /workspace/research/muhurta_activity_rules/architecture/validate.py
```

No input generators run. The helper reads frozen_pass2 plus declarative architecture artifacts and writes validation/example/drift reports locally. Re-running it checks the same frozen payload and reports current live drift without importing it. Neither a Dart runtime test nor an ephemeris implementation is supplied.
