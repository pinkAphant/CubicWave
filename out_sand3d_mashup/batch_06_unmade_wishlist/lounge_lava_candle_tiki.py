"""Carved ceramic tiki mug votive holder with glowing interior flame (96x96x155 mm)."""
import sand3d as s3d

TIKI = ("ceramic", "#7A4220")
FLAME = ("light", "#FF9A24")
EYE = ("ceramic", "#F6F2E8")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("tiki_mug", 92, 148), *TIKI))
        parts.append(s3d.at(s3d.material(s3d.sphere("tiki_glow", 46), *FLAME), z=118))
    parts.extend([
        s3d.at(s3d.material(s3d.box("tiki_brow", 68, 12, 14), *TIKI), y=-46, z=104),
        s3d.at(s3d.material(s3d.box("tiki_eye_l", 18, 10, 14), *EYE), x=-18, y=-46, z=86),
        s3d.at(s3d.material(s3d.box("tiki_eye_r", 18, 10, 14), *EYE), x=18, y=-46, z=86),
        s3d.at(s3d.material(s3d.box("tiki_mouth", 46, 10, 22), *EYE), y=-46, z=44),
    ])
    return s3d.assembly("lounge_lava_candle_tiki", *parts)
