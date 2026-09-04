# INKBORNE — Roadmap & Architecture of Record

**Status date:** 2026-09-03 · Branch `import/inkborne-v0.3.0-phase10`.
This is the living plan. It is derived from authenticated repository state and current primary sources, not from memory. Authority for the hard rules is [`AGENTS.md`](../../AGENTS.md) (the 12 non-negotiable invariants + the Factory↔Game boundary).

## 1. What INKBORNE is

A deterministic manga game. The player starts a volume (seed, a fixed cast of 3–5 original characters, a premise, a tone). Each turn the game shows the current manga spread and **three legal story beats**; the player picks one and the engine compiles that beat into a page/spread — shots, poses, layout, dialogue, tone — from pre-made art parts. Nothing is drawn or generated at runtime. Genre drifts with the player's choices; encounters use genre-specific rule "lenses"; chapters close on editor mandates. Same seed + same choices = identical manga, always.

Two technically separate products (AGENTS.md boundary): an **offline Factory** (Python, CPU; may generate/curate assets) and the **Game runtime** (Godot 4.7, GDScript; no model, no network, no GPU requirement). The Game consumes a frozen, rights-traceable content catalog and never knows how an asset was produced.

## 2. Art route (decided)

**R7b — author once, compose forever.** A character is authored one time as layered, style-neutral masters (hair, face, eyes, clothing, hands…) generated on standardized asset sheets, cut into parts, and assembled at runtime into a Godot-native 2D rig (`Skeleton2D` + mesh + artist-authored corrective poses). Backgrounds are procedural/authored environment kits. Everything renders through the existing deterministic ink/tone shader, so one asset spans the whole visual/genre range without regeneration (invariant 6).

Why this route: it turns **character identity consistency from a per-panel generation problem into a once-per-character authoring problem** — removing any need for runtime models, paid image APIs, or a discrete GPU. Generation of the source sheets is manual, through subscription image tools; the sheets are the only place "AI" touches the pipeline, and every cut part becomes a rights-bound, hashed `ApprovedMasterAsset` before it can ship.

Alternate under evaluation: an external 2D-puppet runtime instead of the Godot-native rig — decided by the P1/D1 benchmark, not assumed.

## 3. What is built and verified

- **Deterministic renderer**: Godot 4.7 panel shader matches the Python reference renderer within a max channel delta of **1** on all four style profiles (tolerance 16). First real Godot execution recorded; golden-render contract + receipt path in place.
- **Golden identity fix**: goldens now hash **decoded pixels**, not PNG container bytes (container bytes diverge per platform/zlib while decoded pixels are identical) — ADR-0020.
- **Godot evidence boundary**: `--headless` binds the dummy renderer and cannot produce a receipt; a live driver + project import step is required — ADR-0019, ADR-0021.
- **Deterministic ledger**: run-state hash is stable across runs and platforms.
- **Rights/provenance gate**: unknown/denied model dependencies block export; every master carries a rights decision + full dependency graph.
- **Schemas**: Candidate / ApprovedMaster / RuntimePanel / Provenance / RunLedger / Catalog / Golden / Rights, frozen-strict, JSON-schema exported.

## 4. What is not proven (load-bearing unknowns)

1. **Does a rigged puppet + correctives read as drawn manga, not VTuber puppetry?** — the decisive quality question. Probe D1: 4 authored sheets → cut → Godot-native rig → 25 predetermined panels → blind rating (target ≥ 80% "reads as drawn", 0 identity confusions, ≤ 3 anatomy errors).
2. Godot-side replay determinism for rig deformation/IK/camera (must be fixed-step + seeded).
3. The panel director, beat-choice UI, environment kits, motion-comic layer.

## 5. Coverage vs the ceiling

- **Modern-setting genres** (romance, comedy, mystery, drama, urban action): reachable with the current system once D1 passes.
- **Fantasy/adventure shōnen**: reachable with additional part families (power VFX, large-scale threats, cast tiers) and world packs.
- **Dense-ink / brush-line masters** (heavy-hatching seinen): the ceiling. Flat-fill masters + a dot-tone shader will not reach that texture density; it requires implementing the declared-but-unbuilt shader axes (hatching, brush line modulation, importance-weighted line weight) and a higher hand-authored "hero art" share. Stated honestly as "in the direction of", not "matches", until measured.

## 6. Build order after D1

1. Renderer axes (hatching, brush line, line weight, borders, deformation) — the only gap prompts cannot buy.
2. World packs (environment kits per setting).
3. Cast tiers + power VFX families.
4. Story grammar (arc templates, beat grammar, encounter lenses, editor mandates).
5. Content packs + web-export budget.

## 7. Non-negotiables (see AGENTS.md)

No research-dataset pixels / research-only weights / generation framework required by or shipped with the Game. Every `ApprovedMasterAsset` has a final SHA-256 + complete provenance. No `RuntimePanelAsset` enters `res://content/` without a valid rights decision, lineage evidence and shipping approval. Run reproduction is deterministic from RunLedger + catalog version + balance version + seed. Missing/unknown/stale rights evidence fails closed. New runtime derivative kinds (character rig, environment kit, layout template) require an explicit accepted ADR before shipping.
