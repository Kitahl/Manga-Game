import pytest
from inkborne_schemas import DependencyRef
from factory_core.errors import RightsGateError
from factory_core.registry import ModelRegistry
from factory_core.rights import validate_dependencies

def test_rights_registry_allows_fixture_and_denies_blocked_model(repo_root):
    registry = ModelRegistry.load(repo_root / "config/licenses.yaml")
    validate_dependencies((DependencyRef(component_id="fixture-manual-tool",revision="1.0.0",sha256="f7d497a70b1cb5fc75a4c6cc4fb222f21af32e9e9a9e544d94664541f1f650f9"),), registry)
    with pytest.raises(RightsGateError):
        validate_dependencies((DependencyRef(component_id="noobai-xl-1.0",revision="1.0",sha256="c1bed239d04d59ec3d53d0a55f2d0ad8626865f35a5c14d9f991fbed90f5ddc4"),), registry)
