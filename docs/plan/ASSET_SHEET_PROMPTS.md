# INKBORNE ASSET SHEET PROMPTS — V1 (2026-09-02)

Companion to the roadmap (route R7b). Every generated image is a **Candidate**; nothing is authoritative until cut → validated → reviewed → approved → locked (AGENTS.md invariants 3, 4, 11).
Transport = subscription UIs, manual (ChatGPT Images; Gemini app). No API keys.

Design rule that shapes every prompt: **masters are style-neutral.** Clean black ink + flat colour regions + transparent/flat background. No screentone, no gradients, no lighting drama, no text, no borders. Genre, tone, contrast, colour mix and line weight come from the runtime shader (invariant 6). Only **hero art** (§4.16) may be fully rendered.

---

## 0. How to use

1. Paste **Block A (style bible)** once at the top of the conversation. Paste **Block B (sheet contract)** filled in for the specific sheet. Then the **family prompt** from §3.
2. Attach references: ChatGPT → upload the approved DNA images in the same message. Gemini → attach up to 14 images; label them "REF 1 … REF n" in the prompt.
3. Save the output untouched as `raw/<SHEET_ID>.png`. Write the **manifest** (§5) beside it. Never edit the raw file; the cutter does everything.
4. Regenerate the whole sheet if the validator rejects it. Never hand-fix a cell inside a sheet.

Sheet ID grammar: `<CHAR_ID>_<FAMILY>_S<NN>` e.g. `CHAR001_HANDS_S03`. Environment/prop sheets use `ENV_<LOC_ID>_<FAMILY>_S<NN>` / `PROP_<SET_ID>_S<NN>`.

---

## 1. BLOCK A — INKBORNE STYLE BIBLE (paste once per conversation)

```
INKBORNE MASTER STYLE V1 — read fully before generating.

You are producing PRODUCTION SOURCE ASSETS for a manga game, not finished illustrations.
Every image is a technical asset sheet that a script will cut into pieces. Follow the sheet contract exactly.

LINE: clean, confident black ink; consistent line weight (medium, slightly thicker on outer silhouettes, thinner inside); closed contours; no sketchy or duplicated lines; no gray anti-aliased smudge; pure black (#000) lines.
FILL: FLAT colour regions only — one flat colour per material (skin, hair, eyes, top, bottom, shoes, metal, prop). No gradients, no soft shading, no highlights, no rim light, no screentone, no hatching, no texture. Shading will be added by the game engine.
BACKGROUND: fully transparent PNG. If transparency is impossible, use one flat pure green (#00FF00) background with nothing else on it.
FORBIDDEN: text, letters, numbers, labels, watermarks, signatures, speech balloons, panel borders, drop shadows, glow, blur, vignettes, paper texture, gutters drawn as lines.
CANVAS: exactly the size and grid stated in the sheet contract; equal cells; each subject fully inside its cell with the stated margin; nothing crosses a cell boundary; nothing touches the sheet edge.
CAMERA: orthographic feel, eye-level, no perspective distortion unless the contract says so; same scale in every cell of the sheet.
STYLE FAMILY: modern Japanese manga/anime line art (clean shōnen/seinen production model-sheet look), realistic proportions ~7 heads unless stated; no chibi unless stated.
ORIGINALITY: characters are original designs owned by INKBORNE. Do not reproduce any existing copyrighted character, logo, brand, or a named artist's signature style.
CONSISTENCY: when reference images are attached, the character must match them EXACTLY — face shape, eye shape, hair silhouette, hair parting, clothing, accessories, colours, proportions. Change only what the sheet contract names under VARIATION.
OUTPUT: one image, nothing else. No commentary inside the image.
```

## 2. BLOCK B — SHEET CONTRACT (fill in per sheet)

```
INKBORNE ASSET SHEET V1
SHEET_ID: <CHAR001_HANDS_S03>
TYPE: <FAMILY>
CHARACTER: <CHAR001 — one-line canonical description> | or: NONE
REFERENCES: <REF 1 = front DNA, REF 2 = 3/4 DNA, REF 3 = profile DNA> | or: NONE
CANVAS: <4096 x 4096>  (ChatGPT: choose the largest square; Gemini: 4K)
GRID: <4 columns x 4 rows>, equal cells, cell margin 15%, no overlap, no drawn grid lines
COUNT: <16> subjects, exactly one subject per cell, filled in reading order left-to-right, top-to-bottom
BACKGROUND: transparent (fallback: flat #00FF00)
CAMERA: fixed, eye-level, orthographic, identical scale in every cell
LIGHTING: none (flat)
VARIATION ALLOWED: <only the hand gesture>
EVERYTHING ELSE: identical to the references
CELL LIST (row, column → subject):
<r1c1 …>
```

Platform notes
- **ChatGPT Images:** supports transparent background and multi-image references. Ask explicitly: "transparent background PNG". If the result has a checkerboard drawn as pixels, regenerate. Use the same chat for one character; start a new chat per character so references don't bleed.
- **Gemini app (3.1 Flash Image / Pro):** supports up to 14 reference images; up to 4 character references for consistency. Request "4K". It may ignore cell counts → the validator catches it; regenerate. Transparency support varies → default to the #00FF00 fallback and let the cutter key it out.

---

## 3. FAMILY PROMPTS

Each block = the text placed after Block B. `[…]` = fill in.

### 3.1 CHAR_DNA — turnaround (2×3, 6 cells) — **D1 required**
```
TYPE: CHAR_DNA. GRID 2 columns x 3 rows, COUNT 6, full body head-to-toe, standing neutral A-pose, arms slightly away from body, feet apart, neutral face, mouth closed.
Character: [NAME/ID]. [Age range, build, height impression, face shape, eye shape and colour, hair length/style/parting/colour, skin tone, default outfit piece by piece with colours, signature accessory, one distinctive silhouette feature].
CELL LIST: r1c1 front · r1c2 front three-quarter left · r2c1 left profile · r2c2 rear three-quarter left · r3c1 back · r3c2 canonical head-and-shoulders close-up, front three-quarter.
Same height and scale in every full-body cell; the close-up cell is the only larger-scale cell.
```

### 3.2 FACE_DNA — expressions (3×4, 12 cells) — **D1 required**
```
TYPE: FACE_DNA. GRID 3 columns x 4 rows, COUNT 12, head-and-shoulders, front three-quarter (same angle as REF close-up), same hair, same neckline.
VARIATION ALLOWED: facial expression only (eyebrows, eyelids, mouth, slight head tilt ≤ 10°).
CELL LIST: neutral · soft smile · wide grin · laugh · sad · crying · angry · furious/shouting · surprised · afraid · disgusted/annoyed · determined/serious.
```

### 3.3 HEAD_ANGLES (3×3, 9 cells)
```
TYPE: HEAD_ANGLES. GRID 3x3, COUNT 9, head-and-shoulders, neutral expression.
CELL LIST: front · front 3/4 left · left profile · front 3/4 right · right profile · front looking up (low angle) · front looking down (high angle) · 3/4 left looking up · 3/4 left looking down.
```

### 3.4 EYES_MOUTHS — components (4×4, 16 cells)
```
TYPE: EYES_MOUTHS. GRID 4x4, COUNT 16. Cells 1–8: the character's EYE PAIR only (both eyes + brows, cropped, same scale): open neutral · half-closed · closed · wide · angry · sad · looking left · looking right. Cells 9–16: MOUTH only: closed · slight smile · open smile · open shout · grimace · pout · teeth clench · "o".
Each component isolated on transparent background, nothing else in the cell.
```

### 3.5 HANDS (4×4, 16 cells) — **D1 required**
```
TYPE: HANDS. GRID 4x4, COUNT 16, this character's hands and sleeves only, wrist to fingertips, same scale.
CELL LIST: relaxed open · fist · pointing · palm out (stop) · grip on vertical handle · grip on horizontal handle · thumbs up · peace sign · holding phone · holding cup · reaching forward · clenched at side · open in surprise · gentle touch · claw/tense · back of hand relaxed.
Alternate left and right hands across cells.
```

### 3.6 POSE_STANDING (2×3, 6 cells) — **D1 required**
```
TYPE: POSE_STANDING. GRID 2x3, COUNT 6, full body, front three-quarter, same outfit, same scale.
CELL LIST: relaxed standing · hands in pockets · arms crossed · leaning on unseen wall · looking over shoulder · pointing forward.
```

### 3.7 POSE families (one sheet each, 2×3, 6 cells)
Use the POSE_STANDING block and swap the CELL LIST:
- `POSE_SITTING`: chair upright · slouched · floor cross-legged · knees hugged · leaning forward on table · perched on edge.
- `POSE_WALK_RUN`: walk mid-stride · walk brisk · jog · sprint · skid stop · stumble.
- `POSE_ATTACK`: wind-up · straight punch · high kick · overhead swing · lunge thrust · follow-through.
- `POSE_DEFENSE`: guard up · block high · dodge lean · crouch · knocked back · on one knee.
- `POSE_EMOTE`: hands on face · reaching out · collapsed to knees · fist raised · bow · embrace (arms only, partner absent).
- `POSE_INTERACT` (two-character): 2×2, 4 cells, both characters, fixed left/right placement: handshake · shoulder grab · face-to-face argument · one supporting the other. Attach both DNA sets.

### 3.8 OUTFITS (2×3, 6 cells)
```
TYPE: OUTFITS. GRID 2x3, COUNT 6, full body A-pose front three-quarter, same body and face.
VARIATION ALLOWED: clothing only. CELL LIST: [school uniform] · [casual] · [rain coat/jacket] · [formal] · [combat/practical] · [sleepwear/home].
```

### 3.9 HAIR_STATES (2×3, 6 cells)
```
TYPE: HAIR_STATES. Head-and-shoulders front 3/4. VARIATION: hair only. CELL LIST: default · wind-blown left · wet/rain · tied back · messy/after fight · hood/hat over hair.
```

### 3.10 OVERLAYS — damage/weather (4×4, 16 cells)
```
TYPE: OVERLAYS. GRID 4x4, COUNT 16. Isolated overlay marks on transparent background, drawn as ink + one flat colour, sized to fit a full-body figure at the DNA scale, no figure drawn: bruise · cut on cheek · blood streak · sweat drops · tears · dirt smear · rain droplets on clothing · torn sleeve edge · bandage · blush · scratch marks · soot · wet hair drip · frost breath · scar · burn mark.
```

### 3.11 CORRECTIVES — hard poses (2×2, 4 cells)
```
TYPE: CORRECTIVES. GRID 2x2, COUNT 4, full body, this character. These are the poses a puppet cannot deform into: extreme foreshortened punch toward camera · profile turned fully away · low-angle heroic stance from below · falling/tumbling. Keep line and flat fill rules; no dramatic lighting.
```

### 3.12 PROPS (4×5, 20 cells)
```
TYPE: PROPS. CHARACTER: NONE. GRID 4x5, COUNT 20, each prop isolated, front three-quarter, same scale relative to a 7-head figure.
CELL LIST: [smartphone] · [umbrella closed] · [umbrella open] · [school bag] · [katana] · [knife] · [convenience-store bag] · [coffee cup] · [notebook] · [key ring] · [bicycle] · [lantern] · [pistol] · [bat] · [flowers] · [letter] · [headphones] · [camera] · [wristwatch] · [mask].
```

### 3.13 ENV_MODULES (3×3, 9 cells) — per location
```
TYPE: ENV_MODULES. CHARACTER: NONE. GRID 3x3, COUNT 9, modular background pieces for [LOCATION e.g. rainy city alley], each isolated, consistent eye-level camera and vanishing direction (front-left), flat fills, clean ink.
CELL LIST: [wall segment with pipes] · [doorway] · [vending machine] · [neon sign frame, blank] · [fire escape] · [dumpster] · [puddle patch] · [power pole with cables] · [awning].
```
Other location sets: `ENV_APARTMENT`, `ENV_CONVENIENCE_STORE`, `ENV_SCHOOL_ROOFTOP`, `ENV_TRAIN_PLATFORM`, `ENV_CAFE` — same block, swap list.

### 3.14 FACADES (2×3, 6 cells) · FURNITURE (3×4, 12) · CLUTTER (4×5, 20)
Same as ENV_MODULES with the family name and a fitting cell list (façades: shopfront · apartment block face · school gate · station entrance · temple gate · ruined wall; furniture: bed · desk · chair · sofa · table · shelf · counter · locker · bench · vending fridge · kotatsu · window frame; clutter: cans · posters (blank) · cables · plants · boxes · bags · books · bottles · signs (blank) · bicycles · cones · bins · crates · laundry · lanterns · stools · buckets · pipes · tyres · leaves).

### 3.15 VFX_ELEMENTS (4×5, 20 cells) — ink only
```
TYPE: VFX_ELEMENTS. CHARACTER: NONE. GRID 4x5, COUNT 20, pure black ink marks on transparent background, no colour: speed-line burst · radial focus lines · impact star · dust puff · smoke curl · rain streaks · sparkle cluster · sweat drop · vein/anger mark · shock lines · slash arc · shockwave ring · debris chips · spark scatter · steam wisp · water splash · flame lick · electricity arc · petal drift · feather drift.
```

### 3.16 HERO / SPLASH ART (1 cell, full render) — the only non-neutral family
```
TYPE: HERO. One image, portrait 3:4, fully rendered professional manga illustration (ink, screentone, dramatic lighting allowed; no colour unless the genre block says colour). Attach the character DNA. Scene: [beat description, e.g. "protagonist mid-air, katana drawn, rain frozen around them, city lights below, low angle"]. No text.
```

---

## 4. GENRE PROMPT BLOCKS

For **masters** (§3.1–3.15) genre is NOT applied — they stay neutral; the shader supplies genre. Use these blocks only for **HERO art**, **genre-specific VFX sheets**, and the **cast/premise design phase** (deciding what the character looks like). Append one to Block A.

```
GENRE: SHŌNEN ACTION — bold thick outer lines, high contrast, dynamic diagonal composition, speed lines, impact frames, dense black shadow shapes, foreshortening, intense expressions, explosive motion; screentone medium-coarse.
GENRE: SEINEN DRAMA — restrained line weight, realistic anatomy, quiet framing, heavy use of negative space, fine screentone gradients, subdued expressions, urban detail, cinematic wide shots.
GENRE: SHŌJO ROMANCE — fine delicate lines, large expressive eyes with detailed highlights, soft hair rendering, flower/sparkle/petal motifs, airy compositions, light tone, gentle expressions, decorative borders allowed in hero art only.
GENRE: HORROR / NOIR — heavy blacks, cross-hatching, distorted proportions on threats, harsh single light sources, rain and reflections, unsettling stillness, extreme close-ups of eyes, tone crushed to black and white.
GENRE: MYSTERY — precise architectural backgrounds, clue objects rendered clearly, clean mid-weight lines, cool controlled lighting, evidence-board compositions, faces in three-quarter with attentive eyes.
GENRE: COMEDY — simplified faces at moments of reaction, chibi-style deformation allowed for reaction cells only, exaggerated expressions, sweat drops and shock lines, flat bright fills.
GENRE: MANHWA (colour mode) — full colour with flat cel shading, soft rim light, vertical-scroll friendly tall compositions; keep line art crisp.
```

Genre VFX sheets: reuse §3.15 with a genre block and a themed list (e.g. SHŌJO: sparkles, petals, bubbles, lace corners, heart motifs; HORROR: drips, cracks, scratches, static, shadow tendrils).

---

## 5. MANIFEST + PROVENANCE (one JSON per sheet, written by you at save time)

```json
{
  "sheet_id": "CHAR001_HANDS_S03",
  "family": "HANDS",
  "character_id": "CHAR001",
  "generator": "chatgpt-images",            // or "gemini-app"
  "model_label_shown_in_ui": "GPT Image ..." ,
  "generated_at": "2026-09-02T21:14:00Z",
  "prompt_version": "INKBORNE_SHEET_PROMPTS_V1/3.5",
  "prompt_text_sha256": "<sha256 of the exact pasted text>",
  "reference_asset_ids": ["CHAR001_DNA_front", "CHAR001_DNA_3q", "CHAR001_DNA_profile"],
  "canvas": [4096, 4096],
  "grid": [4, 4],
  "count": 16,
  "background": "transparent",              // or "#00FF00"
  "cells": ["hand_relaxed_open", "hand_fist", "..."],
  "terms_url": "https://openai.com/policies/terms-of-use/",
  "terms_checked_at": "2026-09-02",
  "raw_sha256": "<sha256 of raw PNG>"
}
```
The cutter names outputs from `cells[]`, never from anything drawn in the image (there is nothing drawn). Approved cells get their own `ApprovedMasterAsset` + `ProvenanceRecord` pointing back to `sheet_id` + cell index.

---

## 6. VALIDATOR (what the cutter rejects before a human sees it)

| Check | Action |
|---|---|
| cell count ≠ COUNT, or drawn grid lines | REGENERATE |
| subject touches cell boundary or sheet edge | REGENERATE |
| empty cell / two subjects in one cell | REGENERATE |
| residual non-transparent background, gradients, tone, text detected | REPAIR (key-out) or REGENERATE |
| duplicate cells (DreamSim/pixel similarity) | REJECT cell |
| identity drift vs DNA (CLIP/DINO/DreamSim ensemble below tuned threshold) | FLAG → human |
| WD tagger reports hair/outfit tags different from DNA | FLAG → human |
| anatomy (hand keypoints count, face/eye count) | FLAG → human |

---

## 7. D1 MINIMUM SET (the probe)

Four sheets for one original character: **3.1 CHAR_DNA → 3.2 FACE_DNA → 3.5 HANDS → 3.6 POSE_STANDING**, generated in that order, each later sheet attaching the approved DNA cells as references. Plus one **3.11 CORRECTIVES** sheet if the first four pass validation. ~40 cells. Everything downstream (cut, ink, rig, 25 panels, blind rubric) is mine.

---

## 8. V1.1 ADDITIONS — scene-building families (scenes are assembled, never generated)

A scene = character rig + backdrop layers + environment modules + props + extras + VFX + layout + shader. These families fill the gaps the runtime needs to assemble wide, populated or threatening scenes.

### 8.1 BACKDROP_LAYERS (2×2, 4 cells) — per location × time × weather
```
TYPE: BACKDROP_LAYERS. CHARACTER: NONE. GRID 2x2, COUNT 4, widescreen plates for [LOCATION, e.g. city skyline from a rooftop], [TIME: day|dusk|night], [WEATHER: clear|rain|snow]. Each cell is ONE DEPTH LAYER of the same view, drawn so the four stack exactly: r1c1 SKY (sky, clouds, moon/sun only) · r1c2 FAR (distant skyline/mountains, silhouette detail) · r2c1 MID (main buildings/structures) · r2c2 NEAR (foreground railing, poles, cables, foliage). Same camera, same horizon line in all four; transparent outside each layer's own content. Flat fills + clean ink; no tone, no lighting.
```
Runtime stacks these with parallax (motion-comic spec §11).

### 8.2 ESTABLISHING_PLATES (1×2, 2 cells)
```
TYPE: ESTABLISHING_PLATES. CHARACTER: NONE. GRID 1x2, COUNT 2, two wide shots of [LOCATION] from different eye-level angles (front-left, front-right vanishing). Full scene, no people, flat fills, clean ink, no text on signs (blank sign faces). Used only for establishing panels; characters are composited on top.
```

### 8.3 CROWD_EXTRAS (4×4, 16 cells)
```
TYPE: CROWD_EXTRAS. CHARACTER: NONE. GRID 4x4, COUNT 16, anonymous background people, full body, varied age/build/clothing, simplified faces (no detail beyond nose/eye marks), same scale as a 7-head figure, walking/standing/sitting mix. Flat fills, clean ink. Must NOT resemble any cast character.
```

### 8.4 VEHICLES (2×3, 6 cells)
```
TYPE: VEHICLES. CHARACTER: NONE. GRID 2x3, COUNT 6, each vehicle isolated, front three-quarter: [scooter] · [sedan] · [taxi] · [bus] · [train car exterior] · [bicycle]. Flat fills, clean ink, blank plates/signage.
```

### 8.5 THREATS / CREATURES (2×3, 6 cells) — horror/action antagonists that are not cast
```
TYPE: THREATS. GRID 2x3, COUNT 6, one original creature or masked antagonist design: front · 3/4 · profile · attack pose · looming/emerging pose · close-up of head. Same rules as CHAR_DNA (flat fills, clean ink). Design brief: [description]. Original design only.
```

### 8.6 INTERIOR_ROOMS (2×2, 4 cells)
```
TYPE: INTERIOR_ROOMS. CHARACTER: NONE. GRID 2x2, COUNT 4, the same room [apartment bedroom] from four camera positions (door, window, corner high, floor low), furniture drawn as part of the room, empty of people, flat fills, clean ink. Used as scene plates when modules are insufficient.
```

### 8.7 COVER (1 cell, full render) — hero variant
Use §3.16 HERO with: "Volume cover, portrait 2:3, title area left blank at the top third, full cast composition, [GENRE block]."

### 8.8 MOOD_REFERENCE (1 cell) — design reference only, never an asset
```
TYPE: MOOD_REFERENCE. One fully rendered scene of [beat] in [GENRE]. This image is a target for the art director and the shader tuning; it is NOT cut and NOT shipped.
```

### What still is not a sheet, by design
- Lighting, weather tint, tone, contrast, line weight → shader profiles.
- Rain/snow/speed lines/impact → procedural VFX + §3.15 ink elements.
- Speech balloons, SFX lettering, panel borders → procedural, licensed fonts.
- Camera angle, panel layout, reading order → panel director.
- Two-body contact beyond §3.7 POSE_INTERACT → CORRECTIVES or HERO art.

---

## 9. V1.2 ADDITIONS — genre packs (what each genre needs beyond the core)

Rule: **core sheets are genre-neutral and shared**; a genre pack adds only the poses, expressions, props, threats and locations that genre cannot fake with the shader. Same Block A/B and the same flat-fill rules. Each pack = 3–5 sheets per character or per location.

### 9.0 Cross-genre gaps (needed by every genre, add to core)
- **BODY_ANGLES (2×3, 6):** full body neutral stance from low angle (worm's eye) · high angle (bird's eye) · front 3/4 low · front 3/4 high · back 3/4 high · extreme low heroic. Cinematic shots die without these.
- **POSE_DAILY (2×3, 6):** eating · on phone · sleeping · reading · carrying bag · under umbrella.
- **CHAR_DNA_ALT (2×3, 6):** the same character as child (flashback) · injured/bandaged · older · rain-soaked · alternate hairstyle · disguise. Attach DNA.
- **PROPS_HELD_VARIANTS (4×4, 16):** the character's hand + each signature prop at 4 angles each (phone, weapon, cup, bag).

### 9.1 ACTION / SHŌNEN pack
- **POSE_WEAPON_<type> (2×3, 6)** per weapon (katana, knife, bat, pistol): ready · draw · strike · overhead · guard · sheath/lower. Weapon drawn with the hand.
- **POSE_ATTACK_2 (2×3, 6):** jump kick · uppercut · grapple grab · throw · charge · finishing blow (foreshortened toward camera).
- **POSE_HIT (2×3, 6):** punched face · gut hit · knocked down · skidding · blocking with forearms · spitting blood (overlay).
- **POSE_INTERACT_COMBAT (2×2, 4):** clinch · both mid-swing · one pinned · shoulder throw (both DNA sets).
- **THREATS pack (§8.5)** ×2–3 antagonist designs + **CROWD_EXTRAS** for onlookers.
- **VFX_ACTION (4×5, 20, ink only):** afterimage strokes · dust wave · crack lines · shatter shards · sword arc trails · muzzle flash shape · blood spatter · ground burst · wind sheet · shockwave ring.
- **ENV_DAMAGE (3×3, 9):** broken wall · shattered window · cracked ground · fallen sign · debris pile · bent pole · smoke column base · fire base · rubble slope.

### 9.2 ROMANCE / SHŌJO pack
- **FACE_DNA_ROMANCE (3×4, 12):** shy · flustered/blush · tender · longing · pouting · teasing · surprised-happy · tearful smile · closed-eyes calm · sideways glance · lip bite · laughing softly.
- **POSE_INTERACT_ROMANCE (2×2, 4)** ×2 sheets: hand-hold · embrace · forehead touch · near-kiss / shared umbrella · piggyback · wiping tear · back-to-back (both DNA sets).
- **POSE_QUIET (2×3, 6):** looking at window · hugging knees · hair tuck · holding letter · waiting at gate · sitting close (single character, partner absent).
- **VFX_SHOJO (4×5, 20, ink):** petals · sparkles · bubbles · lace corners · soft bursts · heart-motif shapes · light rays · flower clusters.
- Locations: school rooftop · cafe · station platform · riverside · festival (ENV_MODULES + BACKDROP_LAYERS).

### 9.3 HORROR / NOIR pack
- **FACE_DNA_HORROR (3×4, 12):** dread · terror (wide) · unhinged grin · empty stare · sweating panic · silent scream · looking behind · covering mouth · eyes only lit · half-lit face · bloodied · possessed.
- **POSE_FEAR (2×3, 6):** backing away · cornered crouch · hand on door · flashlight stance · hiding · dragged (foreshortened).
- **THREATS ×2–3** (creature, masked figure, shadow form) with **THREAT_PARTS (4×4, 16):** claws · eyes · mouths · tendrils for close-up composition.
- **VFX_HORROR (4×5, 20, ink):** drips · cracks · static/noise strips · shadow tendrils · scratches · breath fog · flies · handprints · crawling lines.
- **ENV_DECAY (3×3, 9):** mold patches · broken doors · flickering-light fixture · stains · abandoned furniture · boarded window · hospital bed · corridor segment · stairwell.

### 9.4 MYSTERY pack
- **POSE_INVESTIGATE (2×3, 6):** crouch examining · holding evidence to light · flipping notebook · pointing accusation · thinking hand-on-chin · peering through gap.
- **PROPS_EVIDENCE (4×5, 20):** documents (blank) · photographs (blank) · keys · knife in bag · phone with cracked screen · ticket stubs · magnifying glass · badge · map (blank) · locked box …
- **FACE_DNA_MYSTERY (3×4, 12):** suspicious · realising · bluffing · caught · cold smile · interrogating · nervous · relieved · calculating · guilty · innocent-wide · defiant.
- Locations: office · police room · library · alley at night · train interior (INTERIOR_ROOMS + ENV_MODULES).

### 9.5 COMEDY pack
- **FACE_CHIBI (3×4, 12):** super-deformed reaction heads: shock · deadpan · sparkle-eyes · rage-vein · tears-fountain · sweat · blank · drool · smug · dizzy · gloom · hearts. Chibi allowed here only.
- **POSE_CHIBI (2×3, 6):** full chibi body: flailing · collapsed · running · praying · pointing-laugh · sulking.
- **VFX_COMEDY (4×5, 20, ink):** sweat drop · shock lines · anger vein · gloom lines · sparkle burst · "plop" cloud · dizzy spiral · exclamation/question shapes (no letters) · dashes.

### 9.6 SLICE-OF-LIFE / SEINEN DRAMA pack
- **POSE_DAILY** (core) + **POSE_WORK (2×3, 6):** typing · cooking · cleaning · commuting strap · carrying boxes · smoking/drinking at bar.
- **FACE_DNA_SUBTLE (3×4, 12):** tired · resigned · faint smile · suppressed anger · nostalgic · bored · polite mask · disappointed · hopeful · listening · lying · grieving.
- Locations: apartment · convenience store · office · bar · bus stop.

### 9.7 Budget per main character (proposed, counts sheets)
| Set | Sheets | Cells |
|---|---|---|
| Core (DNA, faces, head/body angles, eyes/mouths, hands, 6 pose families, outfits, hair, overlays, correctives, daily, alt, held props) | 20 | ~180 |
| One genre pack | 3–5 | ~40–60 |
| All six packs | 22 | ~260 |
Five characters × (core + 2 packs each) ≈ 130–140 sheets. Locations: ~6 sheets each (modules, façade, interior, backdrop×2, decay/damage). Per the volume's genres, not all packs are needed at once; generate packs when a genre is enabled in a volume.

### What no pack needs (handled elsewhere)
Lighting mood, rain/night tint, screentone density, line weight, colour mode → shader profiles. Speed lines, focus, shake, impact frames → procedural VFX. Balloons, SFX lettering, borders → procedural + fonts. Camera angle choice → panel director choosing among BODY_ANGLES/HEAD_ANGLES. Story-specific one-offs → HERO art.

---

## 10. COVERAGE AUDIT vs ten top manga (2026-09-03) — what "recreate a similar story chapter to chapter" needs

Legal frame first: "similar" = genre, structure, tropes, pacing, visual language. Never the names, designs, logos or a named artist's style (Block A ORIGINALITY; rights QA). Prompts say "ninja-fantasy shōnen", never a title.

| Title (genre) | Demands | Covered now | GAP |
|---|---|---|---|
| Naruto (ninja shōnen) | powers/jutsu VFX, 10+ recurring cast, teams, exam/tournament arcs, fantasy village, flashbacks, transformations | action pack, THREATS, CHAR_DNA_ALT, VFX_ACTION | VFX_POWER, cast tiers, 3-person team poses, throw-weapon poses, fantasy-village world pack, arc templates |
| One Piece (adventure) | exaggerated proportions/stretch, ships & sea, crew of 8+, giants, comedy+action, food | comedy pack, VEHICLES, THREATS | proportion variants, SEA/SHIP world pack, scale system, cast tiers, stretch correctives |
| Berserk (dark fantasy) | dense crosshatch, armour, greatswords, giant monsters, gore, medieval Europe, horses, armies | POSE_WEAPON, THREATS, ENV_DAMAGE, OVERLAYS | **hatching renderer**, MONSTERS_LARGE, gore rating, MOUNTS/ANIMALS, medieval world pack, army CROWD. Ceiling case: flat-fill masters cannot reach Miura texture density; hero art carries it |
| Vagabond (historical) | sumi-e brush lines, kenjutsu, nature, period dress, duels, animals | POSE_WEAPON katana, INTERACT_COMBAT | **brush line-language** (shader line model, not uniform ink), historical-Japan world pack, ANIMALS. Ceiling case #2 |
| Slam Dunk (sports) | basketball poses, court, teams 5v5, uniforms, crowd, sweat/ball VFX, match rules | CROWD, OVERLAYS | POSE_SPORT_<sport>, court kit, **SPORTS encounter lens**, uniforms outfit sheets |
| Kaguya-sama (romcom) | school, mind games, chibi gags, narration boxes | romance + comedy packs, school env | narration/monologue box grammar (text system), psychological lens = mystery×romance (exists as combo) |
| Fruits Basket (shōjo drama) | family cast, animals, seasons, soft style | romance pack, FACE_DNA_SUBTLE | ANIMALS, seasonal BACKDROP variants, soft style profile |
| Gintama (gag/parody) | ensemble, drunk/party poses, parody VFX, tone whiplash | comedy pack | POSE_DAILY extension (party/drunk/eat), tone-whiplash director rule |
| Death Note (thriller) | documents, office/police, supernatural entity, monologue-heavy, cat-and-mouse | mystery pack, THREATS | monologue boxes, DEDUCTION lens rules (contradiction/clue exists in spec) |
| Attack on Titan (horror-action) | giants vs humans scale, gear/wires, city destruction, gore, militaries | THREATS, ENV_DAMAGE, action pack | scale system, GEAR props, gore rating, army CROWD, fortress world pack |

### 10.1 Cross-cutting gaps (these are the real list)

**Art/prompt families to add (V1.3):**
1. **CHAR_LITE tier** (5 sheets: DNA, FACE, HANDS-lite 2×2, POSE_STANDING, one genre pose sheet) for 8–15 recurring secondary characters; **CHAR_CORE** stays for 3–5 leads. Shōnen epics need 12+ named characters; the 3–5 cast cap is per *volume focus*, not per world.
2. **PROPORTION field in CHAR_DNA**: realistic 7-head · heroic 7.5 · cartoon 5.5–6 · chibi 3 (comedy only). One Piece-type casts need cartoon; the rig handles per-character proportions.
3. **VFX_POWER (4×5, ink + one flat energy colour)**: aura · energy ball · beam · slash wave · elemental (fire/water/lightning/wind/earth shapes) · seal/circle · transformation burst · barrier · smoke summon · impact crater.
4. **MONSTERS_LARGE / THREAT_LARGE** with a scale tag (×3, ×10, ×30 human height) + **ANIMALS/MOUNTS (2×3)**.
5. **POSE_SPORT_<sport>**, **POSE_TEAM (2×2 three-person formations)**, **POSE_THROW**, **POSE_PARTY**.
6. **WORLD PACKS** (env sets): modern city (have), school, fantasy village, medieval castle/town, historical Japan, sea/ships, fortress, sports court. Each = modules + façades/interiors + 2 backdrops + damage/decay.
7. **GEAR/ARMOUR outfit sheets** as OUTFITS variants; uniforms per team.
8. **Gore/nudity rating tiers** in OVERLAYS + a rating gate in the director (content rating is a shipping requirement, not art).

**Renderer gaps (engineering, not prompts) — required to span the ten looks:**
- Shader v1 implements ink gain, dot tone, solid black, colour mix, contrast. `hatch_mix`, `border_weight`, `deformation_amount` are declared uniforms but **not implemented**. Needed: crosshatch/hatching (Tonal Art Maps), brush line modulation (Vagabond), line-weight-by-importance, panel border styles, deformation (speed/impact). Target: ~8 style axes, 10 named presets (clean shōnen, bold cartoon, dense dark, brush historical, soft shōjo, gag, noir, sports, thriller, manhwa colour).
- Scale/composition rule for giants and crowds in the panel director.

**Narrative gaps (content system, not art):** arc templates as beat-grammar packs (tournament, training, island/journey, betrayal, siege, timeskip, festival, exam, heist, duel), narration/monologue box grammar, tone-whiplash rule, sports/deduction lenses. This is box B7/B20 work; without it the game makes scenes, not chapters.

### 10.2 Honest verdict
- **Modern-setting genres (romance, comedy, mystery, drama, urban action):** the kit + current system can plausibly match structure and look once D1 passes. High confidence relative to the rest; still zero measured panels.
- **Fantasy/adventure shōnen (Naruto/One Piece/AoT types):** reachable with V1.3 families + world packs + VFX_POWER + cast tiers; the scale system and power VFX are the new engineering.
- **Berserk / Vagabond:** the ceiling. Flat-fill masters + a dot-tone shader will not produce that texture density or brush language. Getting close needs the hatching/brush renderer work above and a much higher hero-art share (30%+, not 5–15%). Say "in the direction of", not "matches", until measured.
- Order of attack after D1: renderer axes (hatch, brush, line weight) → world packs → cast tiers/VFX_POWER → arc templates. Renderer first, because it is the only gap the prompts cannot buy.
