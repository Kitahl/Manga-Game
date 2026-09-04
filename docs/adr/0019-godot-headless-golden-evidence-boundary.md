# ADR-0019 — Godot 4.7 headless golden evidence boundary

Python may prepare and validate the exact render contract, but only a Godot 4.7 process may create the execution receipt. Missing receipt is a hard failure for `inkctl golden godot-check`. A Python-only render must never be relabelled as Godot runtime evidence.

Note (2026-09-01): superseded in mechanism by ADR-0021 — the receipt requires a live rendering driver plus a completed project import; `--headless` binds the dummy renderer and can never create it.
