import json
import re

from factory_core.demo import build
from factory_core.hashing import sha256_file, sha256_image_pixels
from factory_core.reference_renderer import load_style_profiles
from PIL import Image

HEX64 = re.compile(r"^[0-9a-f]{64}$")


def test_pixel_hash_survives_reencoding_that_changes_file_bytes(repo_root, tmp_path):
    build(repo_root, clean=True)
    original = repo_root / "tests/goldens/python_reference/pan-manual-001/style-clean-mono.png"
    reencoded = tmp_path / "style-clean-mono.png"
    with Image.open(original) as image:
        image.convert("RGB").save(reencoded, format="PNG", compress_level=1, optimize=False)
    assert sha256_file(reencoded) != sha256_file(original)
    assert sha256_image_pixels(reencoded) == sha256_image_pixels(original)


def test_expected_json_is_profile_keyed_pixel_hashes(repo_root):
    expected = json.loads((repo_root / "tests/goldens/expected.json").read_text(encoding="utf-8"))
    profile_ids = {profile.profile_id for profile in load_style_profiles(repo_root / "config/style_profiles.yaml")}
    assert set(expected) == profile_ids
    for value in expected.values():
        assert HEX64.match(value)
