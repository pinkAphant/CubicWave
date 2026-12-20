"""Sunflower yellow and turquoise stepped Art Deco corner pilaster column."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E8B838")
TURQ = ("painted_metal", "#2AB7CA")
CREAM = ("painted_metal", "#F4F0E6")


def build():
    parts = []
    # Stepped Art Deco base (550 x 550 x 240)
    parts.append(s3d.at(s3d.material(s3d.box("base_step_1", 550, 550, 120), *YELLOW), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_step_2", 470, 470, 120), *TURQ), z=120))

    # Main fluted pilaster shaft (z=240..2160)
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_shaft", 380, 380, 1920), *YELLOW), z=240))
    for i, fx in enumerate((-110, 0, 110)):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_front_{i}", 48, 24, 1800), *TURQ), x=fx, y=-196, z=280))
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_side_{i}", 24, 48, 1800), *TURQ), x=-196, y=fx, z=280))

    # Stepped Art Deco capital (z=2160..2400)
    parts.append(s3d.at(s3d.material(s3d.box("cap_step_1", 470, 470, 120), *TURQ), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("cap_step_2", 550, 550, 120), *CREAM), z=2280))

    return s3d.assembly("vice_havana_deco_pilaster", *parts)
