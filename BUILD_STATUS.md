# INKBORNE GitHub import status

| Metric | Value |
|---|---:|
| Source baseline | v0.3.0 import |
| Candidate -> Master -> Runtime deterministic demo | 1 |
| Python-reference style corners | 4 |
| Godot golden harness implemented | 1 |
| Godot runtime execution observed in this import (local Windows only, see ADR-0021) | 1 |
| External model/data/review/reader/legal gates | 0 |

Godot runtime evidence: one local Windows execution on 2026-09-01 (Godot 4.7-stable official `5b4e0cb0f`, `--rendering-driver opengl3`, `gl_compatibility`, Intel UHD). `inkctl golden godot-check` reported `status: PASS` over 4 style profiles, `contract_sha256 5e4d2ba1cd7bca6ef4d848203188cb3516f9d70a3cb8f0b09ab78fd9583f24bf`. The evidence files (`artifacts/validation/godot_golden/execution_receipt.json`, `report.json`, `observed/*.png`) are gitignored local artifacts (`.gitignore`: `artifacts/validation/`) and are not committed; they are reproduced by running `uv run inkctl golden godot-prepare --repo .`, then `Godot_v4.7-stable_win64_console.exe --path apps/game --rendering-driver opengl3 -s res://tests/golden_render.gd`, then `uv run inkctl golden godot-check --repo .`. This has not been observed on CI — see `docs/KNOWN_BLOCKERS.md` item 1.

This repository import deliberately preserves unverified external gates as `0`.
