"""Wall-or-counter UV toothbrush sanitizer pod with hinged front cover."""
import sand3d as s3d

WHITE = ("plastic", "#EAECEF")
UV = ("light", "#8A4DFF")
DARK = ("plastic", "#2A2E35")


def build():
    parts = []
    # Hollowed base shell (142 x 54 x 92)
    base_outer = s3d.at(s3d.material(s3d.box("sanitizer_base", 142, 54, 92), *WHITE), z=0)
    base_cav = s3d.at(s3d.box("sanitizer_cav", 126, 44, 76), z=8)
    base = s3d.cut(base_outer, base_cav)
    parts.append(base)

    # Internal UV-C light bar seated on base floor
    uv_bar = s3d.at(s3d.material(s3d.box("uv_c_bar", 110, 12, 10), *UV), z=8)
    parts.append(uv_bar)

    # Hinged front cover flap
    flap = s3d.at(s3d.material(s3d.box("uv_san_cover", 134, 8, 76), *WHITE), y=-23, z=8)
    flap_grp = s3d.group("uv_san_cover_grp", flap)
    parts.append(s3d.joint("uv_san_hinge", flap_grp, on=s3d.bbox(base, "-Y-Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("uv_toothbrush_sanitizer", *parts)
