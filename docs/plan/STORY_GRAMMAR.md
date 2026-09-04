# INKBORNE — Story Grammar Specification v1

Data contracts for the deterministic story engine: beats, arcs, encounter lenses, editor mandates, dialogue pools. Content files, not code.

These contracts define the content files that drive the story engine. Beats, arcs, lenses and mandates are data, not code. Descriptions of genres and tropes are generic; the game never references real titles, characters, or a named artist's style.

## What INKBORNE is (all you need to know)
A deterministic manga game. The player starts a volume (seed, cast of 3–5 original characters, premise, tone). Each turn the game shows the current manga spread and **three legal story beats**. The player picks one. The engine compiles that beat into a page/spread (shots, poses, layout, dialogue, tone) using pre-made art parts; nothing is drawn or generated at runtime. Genre drifts with choices (a normalized genre vector over K axes). Encounters use genre-specific rules ("lenses"). Chapters end with editor mandates. Everything is data-driven: beats, arcs, lenses and mandates are content files, not code.

Data contracts you must target (from the engineering guide; keep field names exactly):

```
BeatSpec:
  beat_id: str                      # kebab-case, unique
  kind: establish|action|reaction|reveal|choice|consequence|transition|closure
  genre_affinity: {axis: float}      # axes: action, drama, romance, horror, mystery, comedy (0..1 each)
  preconditions: [Predicate]         # over ContinuityState, see below
  effects: [Effect]                  # deterministic state changes applied only after the beat commits
  candidate_query:                   # what art the compiler needs
    characters: {min: int, max: int, roles: [str]}   # roles: protagonist|rival|support|antagonist|extra
    location_tags: [str]
    action_tags: [str]
    expression_tags: [str]
    shot_preferences: [close_up|medium|full|establishing|splash|two_shot|over_shoulder|low_angle|high_angle]
  layout_requirements:
    panel_count: {min: int, max: int}
    tension: low|rising|peak|falling
    allow_splash: bool
    dialogue_load: none|light|medium|heavy
  dialogue_pool_id: str | null
  player_facing_label_template: str  # ≤ 60 chars, imperative, concrete, e.g. "Confront {rival} on the rooftop"
  fallback_beat_id: str | null       # used when no art satisfies candidate_query

Predicate: {field: str, op: eq|ne|gt|lt|gte|lte|has|lacks, value: any}
Effect:    {field: str, op: set|add|sub|push|remove, value: any}

ContinuityState fields you may reference:
  chapter: int, page: int, run_phase: opening|rising|midpoint|crisis|climax|aftermath
  location: str, time: dawn|day|dusk|night, weather: clear|rain|snow|storm
  relationship[<role_a>][<role_b>]: {trust: -3..3, rivalry: 0..3, affection: 0..3, debt: 0..3}
  flags: set of str (e.g. "promise_made", "injury_protagonist", "secret_revealed")
  meters: {momentum: 0..10, composure: 0..5, threat: 0..5, evidence: 0..5, mutual: 0..5}
  genre: {axis: float} (normalized)
```

## Deliverables (in this order, each as one fenced block with the file name on the line above)

1. `beats/core_beats.json` — **60 BeatSpecs** usable across genres: 10 per kind except closure (5) and transition (5), plus 10 extra reaction/choice beats. Every beat has a fallback that is itself a beat in the file. Labels must read like story choices, never mechanics ("Draw before the lights go out", not "Gain momentum").
2. `beats/genre_beats_<genre>.json` — one file each for action, romance, horror, mystery, comedy, drama: **15 beats each**, genre_affinity ≥ 0.6 on that axis. Include at least 3 two-character beats and 2 splash-eligible beats per genre.
3. `arcs/arc_templates.json` — **12 arc templates**: tournament, training, journey/island-hopping, betrayal, siege/defense, timeskip, festival, exam/test, heist, duel, confession-chain, investigation. Format:
   ```
   {arc_id, name, genres: [..], length_chapters: {min,max},
    phases: [{phase_id, run_phase, required_beat_kinds: [..], suggested_beat_ids: [..], exit_condition: [Predicate], mandate_hooks: [str]}],
    hero_moment_slots: [{phase_id, shot: splash|two_shot, condition: [Predicate]}],
    failure_branches: [{from_phase, to_phase, condition: [Predicate]}]}
   ```
4. `lenses/encounter_lenses.json` — rule sets for **6 lenses**: shonen_action, romance_mutual, horror_composure, mystery_deduction, sports_match, comedy_bit. Format:
   ```
   {lens_id, one_line_rule (≤ 90 chars, shown to player), visible_choices: {min:3,max:5},
    meters_used: [..], win_condition: [Predicate], lose_condition: [Predicate],
    choice_templates: [{label_template, effects: [Effect], requires: [Predicate]}]  # 8–12 each
    hidden: [str]}   # what must never be shown
   ```
5. `mandates/editor_mandates.json` — **20 editor mandates** (introduce a rival, raise stakes, colour page, reader mood restless → cliffhanger, etc.): `{mandate_id, label, trigger: [Predicate], satisfied_by: [Predicate], reward: [Effect], penalty: [Effect]}`.
6. `dialogue/dialogue_pools.json` — **30 pools** referenced by beats: `{pool_id, tone, lines: [12 short lines with {speaker_role} and {name} placeholders, ≤ 70 chars each]}`. No profanity beyond mild; no real-world brands.
7. `README_story_grammar.md` — 1 page: how the files fit, how to add a beat, the invariants (a beat never mutates state before commit; every beat has a reachable fallback; labels never expose meters).

## Quality rules
- All JSON must be valid and complete (no `...`, no comments). Unique ids. Every referenced id must exist in the pack.
- Every beat must be reachable: for each beat list at least one arc phase that suggests it, or mark `"orphan": true` at the end (target: 0 orphans).
- Balance check you perform yourself and report at the end: count of beats per kind, per genre, per shot preference; list any genre with < 3 splash-eligible beats.
- Split long files across several replies if needed, but never cut inside a JSON object; say `CONTINUES` and resume with the same file name.
- End with a `SELF-AUDIT` section: assumptions made, ids you could not connect, anything ambiguous in this brief.
