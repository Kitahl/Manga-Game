from pathlib import Path
from factory_core.demo import build
from factory_core.schema_export import export_schemas
repo = Path(__file__).resolve().parents[1]
export_schemas(repo / "schemas")
print(build(repo, clean=True))
