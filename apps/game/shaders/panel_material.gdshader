shader_type canvas_item;
uniform sampler2D ink_tex : filter_linear;
uniform sampler2D ir_tex : filter_nearest;
uniform sampler2D palette_tex : filter_nearest;
uniform float ink_gain = 1.0;
uniform float black_threshold = 0.62;
uniform float tone_frequency = 120.0;
uniform float tone_angle = 0.0;
uniform float tone_softness = 0.08;
uniform float colour_mix = 0.0;
uniform float solid_black_mix = 0.0;
uniform float saturation = 1.0;
uniform float contrast = 1.0;
uniform vec2 render_size = vec2(1600.0, 2400.0);
vec2 rot(vec2 p, float a) { float c=cos(a); float s=sin(a); return mat2(vec2(c, s), vec2(-s, c))*p; }
float dot_pattern(vec2 px, float freq) { vec2 q=fract(rot((px-vec2(0.5))/render_size,tone_angle)*freq)-0.5; return length(q); }
void fragment() {
    float ink=texture(ink_tex,UV).r; vec4 ir=texture(ir_tex,UV); float shade=ir.r; float region=floor(ir.g*255.0+0.5); float exclusion=ir.a;
    vec3 base=texture(palette_tex,vec2((region+0.5)/256.0,0.5)).rgb; float radius=mix(0.05,0.48,shade);
    float pattern=1.0-smoothstep(radius-tone_softness,radius+tone_softness,dot_pattern(FRAGCOORD.xy,tone_frequency));
    float mono=mix(pattern,step(black_threshold,shade),solid_black_mix); mono=mix(mono,shade,exclusion);
    vec3 fill=mix(vec3(1.0-mono),mix(vec3(1.0),base,shade),colour_mix); fill=clamp((fill-vec3(0.5))*contrast+vec3(0.5),vec3(0),vec3(1));
    fill*=1.0-clamp(ink*ink_gain,0.0,1.0); COLOR=vec4(fill,1.0);
}
