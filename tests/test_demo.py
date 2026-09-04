from factory_core.demo import build
from factory_core.verify import verify_repository

def test_demo_build(repo_root):
    result = build(repo_root, clean=True)
    assert result["status"] == "PASS"
    verification = verify_repository(repo_root)
    assert verification["status"] == "PASS"
    assert verification["runtime_panel_count"] == 1
    assert verification["godot_runtime_executions"] == 0
