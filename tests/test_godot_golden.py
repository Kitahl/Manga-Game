import pytest
from factory_core.demo import build
from factory_core.golden import check_godot_goldens, prepare_godot_golden_contract

def test_contract_is_non_execution(repo_root):
    build(repo_root, clean=True)
    result = prepare_godot_golden_contract(repo_root)
    assert result["case_count"] == 4
    assert result["godot_runtime_executed"] is False
    with pytest.raises(ValueError, match="execution receipt is missing"):
        check_godot_goldens(repo_root)

def test_runner_binds_version_and_render_size(repo_root):
    runner = (repo_root / "apps/game/tests/golden_render.gd").read_text()
    renderer = (repo_root / "apps/game/scripts/services/manga_renderer.gd").read_text()
    assert "Engine.get_version_info" in runner
    assert "Vector2(viewport.size)" in runner
    assert "render_size" in renderer
