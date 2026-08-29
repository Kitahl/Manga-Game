# INKBORNE repository authority

Read `BUILD_STATUS.md`, `CODEX_HANDOFF.md`, `docs/AI_INDEX.md`, `docs/KNOWN_BLOCKERS.md`, and `orchestration/TASKS.json` before changing engineering state.

Do not convert an unexecuted Godot, GPU, browser, dataset, model, review, reader, or rights gate into a PASS. Preserve the offline-factory / deterministic-Godot-runtime boundary and exact rights/provenance binding.

## Local verification

```bash
export PYTHONPATH=packages/inkborne_schemas/src:packages/factory_core/src:tools/inkctl/src
python -m pytest -q
python -m inkctl demo-build --repo . --clean
python -m inkctl golden godot-prepare --repo .
python -m inkctl verify --repo .
python -m compileall -q packages tools tests scripts
```
