import math, yaml
from pathlib import Path
import numpy as np
from PIL import Image
from inkborne_schemas import StyleProfile

def load_style_profiles(path: Path):
    return tuple(StyleProfile.model_validate(item) for item in yaml.safe_load(path.read_text(encoding="utf-8"))["profiles"])

def render_runtime_panel(panel_dir: Path, profile: StyleProfile, output: Path):
    ink = np.asarray(Image.open(panel_dir / "ink.png").convert("L"), dtype=np.float32) / 255.0
    ir = np.asarray(Image.open(panel_dir / "ir.png").convert("RGBA"), dtype=np.float32) / 255.0
    palette = np.asarray(Image.open(panel_dir / "palette.png").convert("RGBA"), dtype=np.float32)[0, :, :3] / 255.0
    height, width = ink.shape
    shade = ir[..., 0]
    region = np.floor(ir[..., 1] * 255.0 + 0.5).astype(np.int32)
    exclusion = ir[..., 3]
    base = palette[region]
    yy, xx = np.mgrid[0:height, 0:width]
    x = xx.astype(np.float32) / max(width, 1)
    y = yy.astype(np.float32) / max(height, 1)
    c, s = math.cos(profile.tone_angle), math.sin(profile.tone_angle)
    qx = np.mod((c*x-s*y) * profile.tone_frequency, 1.0) - 0.5
    qy = np.mod((s*x+c*y) * profile.tone_frequency, 1.0) - 0.5
    distance = np.sqrt(qx*qx + qy*qy)
    radius = 0.05 + (0.48-0.05) * shade
    lower, upper = radius-profile.tone_softness, radius+profile.tone_softness
    smooth = np.clip((distance-lower) / np.maximum(upper-lower, 1e-6), 0.0, 1.0)
    smooth = smooth*smooth*(3.0-2.0*smooth)
    pattern = 1.0 - smooth
    solid = (shade >= profile.black_threshold).astype(np.float32)
    mono = (1.0-profile.solid_black_mix)*pattern + profile.solid_black_mix*solid
    mono = (1.0-exclusion)*mono + exclusion*shade
    bw = np.repeat((1.0-mono)[..., None], 3, axis=2)
    coloured = (1.0-shade[..., None]) + base*shade[..., None]
    fill = (1.0-profile.colour_mix)*bw + profile.colour_mix*coloured
    fill = np.clip((fill-0.5)*profile.contrast+0.5, 0.0, 1.0)
    fill *= (1.0-np.clip(ink*profile.ink_gain, 0.0, 1.0))[..., None]
    output.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.round(fill*255.0).astype(np.uint8), "RGB").save(output)
