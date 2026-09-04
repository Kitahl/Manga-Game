# Known blockers

1. Godot 4.7 runtime execution has been observed only locally (2026-09-01, Windows 11, windowed `--rendering-driver opengl3`, `gl_compatibility`); it has **not** been observed on CI. `.github/workflows/shader-golden.yml` is `workflow_dispatch`-only and has never produced a passing execution receipt. Producing one on CI requires a virtual display (`xvfb-run`) plus GL libraries, because Godot 4.7 `--headless` binds the dummy RenderingServer and can never write the receipt (see ADR-0021).
2. GUT is not yet pinned/executed.
3. Production generator, Anime2Sketch, WD, FiftyOne, Manga109-s and GPU gates are not executed.
4. Factory-40 and external-reader gates are not executed.
5. Browser/device budgets and designated commercial rights review are not executed.
