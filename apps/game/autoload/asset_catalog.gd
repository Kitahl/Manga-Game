extends Node

const CATALOG_PATH := "res://content/catalog.json"
var _panels: Dictionary = {}

func _ready() -> void:
    load_catalog()

func load_catalog(path: String = CATALOG_PATH) -> Dictionary:
    _panels.clear()
    if not FileAccess.file_exists(path):
        return {"ok": false, "error": "catalog missing"}
    var parsed: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    if typeof(parsed) != TYPE_DICTIONARY:
        return {"ok": false, "error": "invalid catalog"}
    for row: Variant in parsed.get("panels", []):
        _panels[str(row["asset_id"])] = row
    return {"ok": true, "panel_count": _panels.size()}

func panel_directory(asset_id: String) -> String:
    return "res://content/%s" % str(_panels[asset_id]["path"])

func load_panel_textures(asset_id: String) -> Dictionary:
    var directory := panel_directory(asset_id)
    var meta: Variant = JSON.parse_string(FileAccess.get_file_as_string(directory + "/meta.json"))
    var textures: Dictionary = {}
    for key in ["ink", "ir", "palette"]:
        var image := Image.load_from_file(directory + "/" + key + ".png")
        textures[key] = ImageTexture.create_from_image(image)
    return {"ok": true, "meta": meta, "textures": textures, "directory": directory}
