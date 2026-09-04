# INKBORNE repository authority

This repository contains the INKBORNE v0.3.0 session build. Read `BUILD_STATUS.md`, `CODEX_HANDOFF.md`, `docs/AI_INDEX.md`, `docs/KNOWN_BLOCKERS.md`, and `orchestration/TASKS.json` before changing engineering state.

Do not convert an unexecuted Godot, GPU, browser, dataset, model, review, or rights gate into a PASS. Preserve the offline-factory / deterministic-Godot-runtime boundary and exact rights/provenance binding.

## NON-NEGOTIABLE SYSTEM INVARIANTS — MAY NOT BE RELAXED

Source: *INKBORNE Engineering Workflow & Pipeline Integration Guide v1.2*, section "Non-negotiable invariants" and §1.1 "Two products inside one project". These rules outrank subsystem plans, convenience, optimization, prototype behavior, prior-art recommendations, and agent suggestions.

1. The Factory and Game are separate products. The Game may never depend on Factory execution.
2. No research dataset pixels, research-only model weights, generation framework, prompt, training artifact, review database, or model runtime is required by or shipped with the Game.
3. Every `ApprovedMasterAsset` must have an immutable final SHA-256 (`final_master_sha256`) and complete provenance (`ProvenanceRecord`) covering every model, checkpoint, adapter, reference input, postprocessor, human edit, and rights decision used to create it.
4. No `RuntimePanelAsset` may enter `res://content/` unless its source `ApprovedMasterAsset` has a valid `rights_decision_id`, complete lineage evidence, explicit shipping approval (`shipping_approved: true`), and a verified content hash.
5. `RuntimePanelAsset` is always a deterministic derivative of an approved master and packager version (`approved_master_sha256`, `packaging_version`). Factory-only fields never ship.
6. The exact same approved asset must render throughout the intended visual range without regenerating artwork.
7. Runtime rendering may reinterpret style but may never modify narrative/game state.
8. Run reproduction must be deterministic from `RunLedger` + content catalog version + balance version + seed (`content_catalog_version`, `game_balance_version`, `root_seed`).
9. Every offered choice, selected choice, resolved beat, layout, continuity mutation, and structural style mutation required for replay must be recorded in `RunLedger`.
10. Factory success is measured by **accepted game-ready assets per reviewer-hour and GPU-hour/GPU-dollar**, not raw generations.
11. Missing, unknown, stale, denied, or incomplete rights/provenance evidence fails closed.
12. No agent may weaken, supersede, or remove an invariant without an explicit accepted architecture decision (`docs/adr/`) that names the conflicting authority and migration.

The guide's own six invariants, verbatim, for traceability:

> No research dataset pixels, research-only model weights, or generation frameworks are required by the shipped game.
> Every ApprovedMasterAsset has a final SHA-256 and a complete provenance record including every model, adapter, reference input, postprocessor, and rights decision used to create it.
> No RuntimePanelAsset reaches res://content/ unless its ApprovedMasterAsset has a valid rights_decision_id, complete lineage evidence, and explicit shipping approval.
> The exact same ApprovedMasterAsset-derived RuntimePanelAsset must render across the intended style range without regenerating the artwork.
> Run reproduction is deterministic from RunLedger + content catalog version + seed.
> Factory throughput is measured as accepted assets per reviewer-hour and per GPU-hour, not raw images generated.

## HARD FACTORY ↔ GAME BOUNDARY

| Capability | Factory | Game |
|---|---|---|
| Python | Yes (3.11) | No |
| Godot/GDScript | Optional tooling only | Yes (Godot 4.7-stable) |
| GPU/model inference | Optional | Never |
| Network | Acquisition under policy | Not required |
| External models | Registered adapters only | Never |
| Raw/rejected candidates | Yes | Never |
| Provenance database | Yes | Never opened by runtime |
| Approved masters | Stored | Never shipped directly |
| Runtime panels | Produced | Consumed |
| Canonical runtime state | No | `catalog.json` + `RunLedger`/save |

Adding runtime tagging, embeddings, model inference, a factory-database lookup, or prompt-driven content generation to the Game violates this boundary regardless of how useful the feature appears.
