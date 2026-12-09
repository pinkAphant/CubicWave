"""Giant calavera parade float with candle pillars."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F58A14")
BONE = ("painted_metal", "#F4EFE4")
TEAL = ("painted_metal", "#2A9D8F")
FLAME = ("light", "#FFD166")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("float_bed", 2600, 1200, 220), *ORANGE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_cranium", 920), *BONE), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_pillar_l", 180, 1100), *BONE), x=-950, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("candle_pillar_r", 180, 1100), *BONE), x=950, z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("candle_flame_l", 120), *FLAME), x=-950, z=1320))
        parts.append(s3d.at(s3d.material(s3d.sphere("candle_flame_r", 120), *FLAME), x=950, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("skull_jaw", 420, 260, 220), *BONE), y=-320, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("eye_socket_l", 180, 80, 180), *TEAL), x=-180, y=-420, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("eye_socket_r", 180, 80, 180), *TEAL), x=180, y=-420, z=620))
    return s3d.assembly("wf_ddlm_parade_skull_wagon", *parts)
