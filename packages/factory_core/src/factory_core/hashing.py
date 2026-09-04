import hashlib, json
from pathlib import Path
from typing import Any, Mapping

from PIL import Image

def canonical_json_bytes(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def sha256_image_pixels(path: Path) -> str:
    """Hash an image's DECODED pixels, never its container bytes.

    PNG container bytes are encoder/zlib/platform dependent, so a file hash is not a
    stable cross-platform identity for a rendered image (see ADR-0020). Decoded RGB
    pixels are. The canonical header binds mode and dimensions so that two images with
    identical raw bytes but different geometry cannot collide.
    """
    with Image.open(path) as image:
        rgb = image.convert("RGB")
        header = f"{rgb.mode}:{rgb.width}x{rgb.height}:".encode()
        return hashlib.sha256(header + rgb.tobytes()).hexdigest()

def hash_named_blobs(blobs: Mapping[str, bytes]) -> str:
    digest = hashlib.sha256()
    for name in sorted(blobs):
        name_bytes = name.encode("utf-8")
        blob = blobs[name]
        digest.update(len(name_bytes).to_bytes(8, "big"))
        digest.update(name_bytes)
        digest.update(len(blob).to_bytes(8, "big"))
        digest.update(blob)
    return digest.hexdigest()

def hash_file_manifest(files: Mapping[str, Path], metadata: Mapping[str, Any]) -> str:
    blobs = {f"file:{name}": path.read_bytes() for name, path in files.items()}
    blobs["metadata"] = canonical_json_bytes(metadata)
    return hash_named_blobs(blobs)
