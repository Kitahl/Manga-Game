# INKBORNE / Manga-Game

Deterministic manga-game runtime and offline asset-factory spine based on **INKBORNE Engineering Workflow & Integration Guide v1.2**.

## Baseline

- Godot 4.7-stable, GDScript runtime.
- Python 3.11 offline factory.
- `CandidateAsset -> ApprovedMasterAsset -> RuntimePanelAsset` lifecycle.
- Runtime has no model, dataset, prompt, GPU, or network dependency.
- Exact rights/provenance checks fail closed.
- Deterministic GenreState, DraftEngine, RunLedger, Trophy/CBZ export.
- Python-reference and Godot-headless golden-render contract paths.

## Local verification

```bash
export PYTHONPATH=packages/inkborne_schemas/src:packages/factory_core/src:tools/inkctl/src
python -m pytest -q
python -m inkctl demo-build --repo . --clean
python -m inkctl schema-export --repo .
python -m inkctl golden godot-prepare --repo .
python -m inkctl verify --repo .
```

Godot runtime evidence is not claimed until the exact Godot 4.7 runner executes.
