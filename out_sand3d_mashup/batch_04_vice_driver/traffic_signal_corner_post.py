"""Classic vertical corner-post 3-aspect municipal traffic signal (420x420x3400mm)."""
import sand3d as s3d

HEAD = ("painted_metal", "#F4C400")
POLE = ("steel", "#495057")
TRIM = ("painted_metal", "#1E2228")
RED = ("light", "#FF2A2A")
AMBER = ("light", "#FFAA00")
GREEN = ("light", "#18E860")
WHITE = ("light", "#F0F8FF")
CONCRETE = ("concrete", "#9AA0A6")


def build():
    parts = []
    # Vertical corner-post 3-aspect traffic signal
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("base_1", 420, 260), *CONCRETE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_2", 140, 2240), *POLE), z=260))
    parts.append(s3d.at(s3d.material(s3d.box("sig_box_3", 320, 260, 920), *HEAD), z=2500))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_4", 200, 36), *RED), y=-134, z=3260, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_5", 220, 120, 24), *TRIM), y=-180, z=3355))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_6", 200, 36), *AMBER), y=-134, z=2960, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_7", 220, 120, 24), *TRIM), y=-180, z=3055))
    parts.append(s3d.at(s3d.material(s3d.cylinder("lens_8", 200, 36), *GREEN), y=-134, z=2660, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("visor_9", 220, 120, 24), *TRIM), y=-180, z=2755))
    return s3d.assembly("traffic_signal_corner_post", *parts)
