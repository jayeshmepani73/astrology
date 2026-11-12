# ENVIRONMENT

- Interpreter: `/workspace/.venv-muhurta-schema/bin/python` (Python 3.13.5)
- Packages: see requirements.txt (jsonschema 4.26.0 and dependencies), verified with `pip freeze` in the venv.
- Validate: `cd /workspace/research/muhurta_activity_rules/architecture && /workspace/.venv-muhurta-schema/bin/python validate.py`
- Rebuild (optional, architecture only): `python3 build_scripts/build.py && python3 build_scripts/build2.py && python3 build_scripts/schema_build.py && python3 build_scripts/docs.py`, then validate.
- Timezone: box clock Asia/Calcutta (IST). No network access needed. Frozen inputs read-only.
