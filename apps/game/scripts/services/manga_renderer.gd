class_name MangaRenderer
extends RefCounted

func bind_panel(material: ShaderMaterial, panel: PanelAsset, profile: Dictionary, render_size: Vector2 = Vector2.ZERO) -> void:
    material.set_shader_parameter("ink_tex", panel.ink_texture)
    material.set_shader_parameter("ir_tex", panel.ir_texture)
    material.set_shader_parameter("palette_tex", panel.palette_texture)
    var resolved := render_size
    if resolved == Vector2.ZERO and panel.ink_texture != null:
        resolved = Vector2(panel.ink_texture.get_width(), panel.ink_texture.get_height())
    if resolved != Vector2.ZERO:
        material.set_shader_parameter("render_size", resolved)
    for key in ["ink_gain", "black_threshold", "tone_frequency", "tone_angle", "tone_softness", "hatch_mix", "solid_black_mix", "colour_mix", "saturation", "contrast", "border_weight", "deformation_amount"]:
        if profile.has(key):
            material.set_shader_parameter(key, profile[key])
