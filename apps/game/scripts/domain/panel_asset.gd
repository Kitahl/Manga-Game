class_name PanelAsset
extends RefCounted

var asset_id: String
var sha256: String
var ink_texture: Texture2D
var ir_texture: Texture2D
var palette_texture: Texture2D

static func from_catalog_result(result: Dictionary) -> PanelAsset:
    var panel := PanelAsset.new()
    panel.asset_id = str(result["meta"]["asset_id"])
    panel.sha256 = str(result["meta"]["sha256"])
    panel.ink_texture = result["textures"]["ink"]
    panel.ir_texture = result["textures"]["ir"]
    panel.palette_texture = result["textures"]["palette"]
    return panel
