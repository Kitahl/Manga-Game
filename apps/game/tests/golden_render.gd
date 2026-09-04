extends SceneTree

const AssetCatalogClass = preload("res://autoload/asset_catalog.gd")
const PanelAssetClass = preload("res://scripts/domain/panel_asset.gd")
const MangaRendererClass = preload("res://scripts/services/manga_renderer.gd")

func _init() -> void:
    call_deferred("_run")

func _repo_root() -> String:
    return ProjectSettings.globalize_path("res://").path_join("../..").simplify_path()

func _sha256_file(path: String) -> String:
    var file := FileAccess.open(path, FileAccess.READ)
    if file == null:
        return ""
    var context := HashingContext.new()
    context.start(HashingContext.HASH_SHA256)
    while file.get_position() < file.get_length():
        context.update(file.get_buffer(mini(1048576, file.get_length() - file.get_position())))
    return context.finish().hex_encode()

func _run() -> void:
    var repo_root := _repo_root()
    var contract_path := repo_root.path_join("artifacts/validation/godot_golden/contract.json")
    var contract: Variant = JSON.parse_string(FileAccess.get_file_as_string(contract_path))
    var version := Engine.get_version_info()
    if int(version.get("major", -1)) != 4 or int(version.get("minor", -1)) != 7:
        push_error("Godot golden runner requires Godot 4.7.x")
        quit(1)
        return
    var catalog = AssetCatalogClass.new()
    var catalog_result := catalog.load_catalog()
    if not catalog_result.get("ok", false):
        push_error("catalog load failed")
        quit(1)
        return
    var asset_id := str(contract["runtime_asset_id"])
    var panel = PanelAssetClass.from_catalog_result(catalog.load_panel_textures(asset_id))
    var shader := load("res://shaders/panel_material.gdshader") as Shader
    var observed: Array = []
    var observed_dir := repo_root.path_join("artifacts/validation/godot_golden/observed")
    DirAccess.make_dir_recursive_absolute(observed_dir)
    for case: Variant in contract["cases"]:
        var viewport := SubViewport.new()
        viewport.size = Vector2i(int(contract["render_width"]), int(contract["render_height"]))
        viewport.disable_3d = true
        viewport.render_target_update_mode = SubViewport.UPDATE_ALWAYS
        root.add_child(viewport)
        var rect := ColorRect.new()
        rect.size = Vector2(viewport.size)
        var material := ShaderMaterial.new()
        material.shader = shader
        rect.material = material
        MangaRendererClass.new().bind_panel(material, panel, case["profile"], Vector2(viewport.size))
        viewport.add_child(rect)
        await process_frame
        await process_frame
        await process_frame
        var output_path := observed_dir.path_join(str(case["observed_filename"]))
        viewport.get_texture().get_image().save_png(output_path)
        observed.append({"profile_id": case["profile_id"], "path": "artifacts/validation/godot_golden/observed/" + str(case["observed_filename"]), "sha256": _sha256_file(output_path)})
        viewport.queue_free()
    var receipt := {"schema_version":"1.0","evidence_scope":"GODOT_4_7_HEADLESS_EXECUTION","status":"PASS","godot_runtime_executed":true,"engine_version":{"major":4,"minor":7,"patch":int(version.get("patch",0)),"string":str(version.get("string",""))},"rendering_method":RenderingServer.get_current_rendering_method(),"contract_sha256":_sha256_file(contract_path),"shader_sha256":_sha256_file(repo_root.path_join(str(contract["shader_path"]))),"runner_sha256":_sha256_file(repo_root.path_join(str(contract["runner_path"]))),"observed":observed}
    var receipt_file := FileAccess.open(repo_root.path_join("artifacts/validation/godot_golden/execution_receipt.json"), FileAccess.WRITE)
    receipt_file.store_string(JSON.stringify(receipt, "  ", true) + "\n")
    print("INKBORNE_GODOT_GOLDEN_PASS=" + JSON.stringify({"case_count": observed.size()}))
    quit(0)
