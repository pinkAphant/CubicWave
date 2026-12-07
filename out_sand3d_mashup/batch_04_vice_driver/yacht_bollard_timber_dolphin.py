"""Weathered timber-pile dolphin mooring post with heavy rope wraps (460x460x1280mm)."""
import sand3d as s3d

BODY = ("oak", "#6B4E35")
ACC = ("painted_metal", "#C8A878")
TRIM = ("chrome", "#262A30")
ROPE = ("fabric", "#C8A97E")
STEEL = ("steel", "#262A30")


def build():
    parts = []
    # Weathered timber dolphin piling with multi-turn mooring rope
    parts.append(s3d.material(s3d.cylinder("pile_1", 380, 1220), *BODY))
    parts.append(s3d.at(s3d.material(s3d.cone("cap_cone_2", 400, 80, d2=180), *STEEL), z=1200))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_wrap_3", 410, 42), *ROPE), z=440))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_wrap_4", 410, 42), *ROPE), z=496))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_wrap_5", 410, 42), *ROPE), z=552))
    parts.append(s3d.at(s3d.material(s3d.torus("rope_wrap_6", 410, 42), *ROPE), z=608))
    return s3d.assembly("yacht_bollard_timber_dolphin", *parts)
