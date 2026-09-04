# INKBORNE — Art Pipeline & Reusable Components

The Factory produces rights-traceable parts offline; the Game composes and renders them. No model, network, or GPU is required by the Game. Every external tool below was license-checked against its primary source; a tool is `SHIP-OK` only for the narrow role stated, subject to exact version pinning.

## Pipeline

```
STYLE BIBLE + CHARACTER DESIGN
        ↓  (manual, subscription image tools; the only place generation touches the pipeline)
STANDARDIZED ASSET SHEETS  (grid of style-neutral parts; transparent/flat background)
        ↓  grid cutter (deterministic)
CANDIDATE PARTS  →  alpha cleanup  →  line/ink extraction  →  region/material ids
        ↓  human accept/reject + reason codes  →  provenance + content hash
APPROVED MASTER PARTS  →  Godot-native rig (Skeleton2D + mesh + corrective poses)
                       →  environment kits (procedural 3D → line/tone passes, offline)
        ↓  packager (strips factory-only fields, deterministic pack hash)
res://content/  (frozen catalog)
        ↓  RUNTIME
Narrative state → panel director (shot / pose / layout) → deterministic ink/tone shader
        → procedural VFX + motion-comic camera → cached panel  (RunLedger records every decision)
```

## Design rule that shapes everything

Masters are **style-neutral**: clean black ink + flat colour regions + transparent background. No screentone, gradients, lighting, text, or borders. Genre, tone, contrast, colour mix and line weight come from the runtime shader (one asset renders across the whole style range). Only "hero art" (a small share of panels) is ever fully rendered at authoring time.

## External components (license-checked; roles bounded)

| Component | Role | License | Notes |
|---|---|---|---|
| Godot 4.7 | Game runtime, 2D rig, shaders | MIT | commercial games permitted; integrated-GPU/Compatibility renderer supported |
| Anime2Sketch | ink extraction baseline | MIT | pretrained weights; CPU inference |
| MangaLineExtraction (PyTorch) | manga structural-line extraction | MIT | pretrained weights |
| anime-segmentation | character/background matte (CPU) | Apache-2.0 | foreground matte only, not semantic part maps |
| Coherent Line Drawing | deterministic line pass (no weights) | MIT | backgrounds/props |
| comfyui_panels (core geometry) | recursive-cut panel layout | MIT | node wrapper is optional; core geometry is standalone |
| panel-order estimator | reading-order QA oracle | MIT | validates generated layouts |
| Blender (Freestyle / Geometry Nodes) | offline environment authoring | GPL app | outputs are the creator's; never a runtime dependency |
| libvips | batch image processing | LGPL-2.1+ | authoring service; compliance kept |
| DreamSim / CLIP / DINO | sheet-QA judge (duplicate/identity drift) | MIT / permissive | offline curation only, never a truth for shipping |
| Inochi2D (+ Godot GDExtension) | alternate puppet runtime (under evaluation) | BSD-2 | Godot-4.7 build unverified; decided by benchmark |

Excluded from the core by policy: runtime diffusion or image APIs (violate the Factory↔Game boundary); PatchMatch-based synthesis (active patent to 2030) and unlicensed stylization code (kept out until cleared).

## Renderer status

Shader v1 implements ink gain, dot tone, solid black, colour mix, contrast — verified against the Python reference (max channel delta 1 on four style profiles). Declared-but-not-yet-implemented axes: hatching, brush line modulation, importance-weighted line weight, panel borders, deformation. Implementing these is the main gap to spanning heavier ink styles, and it is engineering the prompts cannot buy.

## Legal baseline

Characters are original designs; prompts describe genres/tropes generically and never name existing works, characters, or a named artist's style. Similarity/character-IP review and platform AI-content disclosure are release-phase requirements tracked separately, not assumed solved.
