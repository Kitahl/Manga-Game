# INKBORNE — Puzzle Board (macro architecture)

Boxes = required capabilities. Sockets = the exact evidence each must satisfy. Status vocabulary: VERIFIED · PARTIAL · UNKNOWN · BLOCKED · REFUTED. External projects are LEADS until independently reproduced.

## Board

```
 GOAL: deterministic, curated, rights-traceable, model-independent manga game whose panels
       reach illustration quality; the runtime never runs a model.

 FACTORY (offline, Python, CPU)                         GAME (Godot 4.7, no model/net/GPU-req)
 [B10' MASTER SHEETS] sheet grammar → image tool →      [B1 SCHEMAS] VERIFIED
        cutter → alpha → ink extract  ......... DESIGNED [B5 RENDER + STYLE RANGE] VERIFIED(synthetic Δ1)
 [B11' LAYERS/RIG] parts → Skeleton2D mesh + correctives [B3 REPLAY] Python hash VERIFIED · Godot side ABSENT
 [B18 ENV KITS] Blender → line/tone passes → kit         [B6' BEAT-CHOICE LOOP] ABSENT (HTML demo proves it)
 [B19 LAYOUT] recursive-cut geometry + reading-order QA  [B20 PANEL DIRECTOR] ABSENT
 [B2 RIGHTS/PROVENANCE] PARTIAL (gate + registry)        [B21 MOTION-COMIC] ABSENT
 [B13 CURATE] cut → validate → review → approve          [B7 GRAMMAR/CONTINUITY] ABSENT
                                                         [B8 EXPORT trophy/CBZ] ABSENT · [B9 PACKS/BUDGETS] ABSENT

 CURRENT ROUTE R7b: author layered masters ONCE → rig + correctives → procedural composition → shader.
   DONE:  B1 · B5(synthetic) · B3(python) · spine gate · Godot render parity
   NEXT:  D1 rig-vs-drawn probe · layout geometry + reading-order QA · replay determinism · web budget
   BLOCKED (needs owner decision): lifecycle-extension ADR (new runtime derivative kinds)
```

## Boxes

| # | Capability | Socket (evidence required) | Status |
|---|---|---|---|
| B1 | Schemas & contracts | frozen-strict models; JSON-schema export identical across platforms; fixture round-trip tests | VERIFIED |
| B2 | Rights / provenance gate | registry denies unknown/denied deps; every master carries a rights decision + dependency graph; SBOM export | PARTIAL |
| B3 | Deterministic replay | run-state hash stable across runs/platforms; same update rule reproduces in GDScript bit-for-bit; save = replay | Python VERIFIED · Godot ABSENT |
| B4 | Master→Runtime packager | factory-only fields stripped; shipped bytes hashed in catalog; runtime rejects tamper; deterministic pack hash | PARTIAL (fixture) |
| B5 | Runtime render + style range | Godot shader ≡ Python reference within tolerance on the style corners; stable across scale | VERIFIED(synthetic) · real-art UNKNOWN |
| B6 | Beat-choice game loop | three legal beats offered; page compiled from the chosen beat; every choice logged to the ledger | ABSENT |
| B7 | Scene grammar + continuity + layout | typed beats; resolution order; fallback ladder tested; templates carry reading order | ABSENT |
| B10' | Generator + master sheets | sheet grammar; per-cell provenance; identity carried by references, not re-prompting | DESIGNED |
| B11' | Line/part decomposition + rig | parts with alpha + ink + region ids; mesh + bones + corrective shapes | DESIGNED |
| B13 | Review / curation | accept/reject + reason codes → registry; throughput = accepted components per reviewer-hour | ABSENT |
| B17 | Quality target | measurable rubric ("reads as drawn" ≥ 80%, 0 identity confusions, ≤ 3 anatomy errors / 25) | PARTIAL |

## Routes

| Route | Verdict | Reason |
|---|---|---|
| **R7b** author masters once → Godot-native rig + correctives → compose → shader | **CURRENT** | dissolves the per-panel identity problem; zero spend, zero GPU; deterministic; reuses the proven renderer |
| R7a same, with an external puppet runtime | ALTERNATE, decided by benchmark | saves authoring tooling; adds an external runtime + determinism risk |
| R1 generate-and-curate flat panels | DEMOTED to hero/corrective-art supply (small share) | still the way to get splash/extreme shots; not the base route |
| R-commissioned hand-drawn art | fallback + hero-art supply | zero ML rights risk; identity solved by construction; cost = artist hours |
| runtime diffusion / page-level generator | REJECTED | violates the Factory↔Game boundary and determinism |

## Demo ladder (no spend, no GPU)

1. **D1** rig-vs-drawn probe (4 sheets → rig → 25 panels → blind rubric).
2. Layout geometry port + reading-order QA (pure code).
3. GDScript replay-determinism probe (seeded steps vs the reference).
4. Web-export size vs budget.
5. Six-panel benchmark scene.

## Falsifier register (samples)

- The golden gate must reject wrong pixels: flip one pixel → the build must fail (control for the pixel-hash gate).
- Replay determinism: a 1-ulp perturbation must change the hash.
- The rights gate must fail closed: an unregistered dependency must block export.
- "Reads as drawn": shuffled-cast control — the human rater must reject mismatched pairs.
