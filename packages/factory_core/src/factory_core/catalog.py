from pathlib import Path
from inkborne_schemas import ContentCatalog, RuntimePanelAsset
from .errors import HashMismatchError
from .hashing import hash_file_manifest
from .io import read_json

class AssetCatalog:
    def __init__(self, root: Path, catalog: ContentCatalog):
        self.root = root
        self.catalog = catalog
        self.by_id = {panel.asset_id: panel for panel in catalog.panels}

    @classmethod
    def load(cls, root: Path):
        return cls(root, ContentCatalog.model_validate(read_json(root / "catalog.json")))

    def panel_ids(self):
        return tuple(sorted(self.by_id))

    def load_panel(self, asset_id: str, verify_hash: bool = True):
        row = self.by_id[asset_id]
        directory = self.root / row.path
        panel = RuntimePanelAsset.model_validate(read_json(directory / "meta.json"))
        if panel.sha256 != row.sha256:
            raise HashMismatchError("catalog/meta hash mismatch")
        if verify_hash:
            metadata = panel.model_dump(mode="json")
            metadata.pop("sha256")
            actual = hash_file_manifest({"ink.png":directory/"ink.png","ir.png":directory/"ir.png","palette.png":directory/"palette.png"}, metadata)
            if actual != panel.sha256:
                raise HashMismatchError("runtime package hash mismatch")
        return panel
