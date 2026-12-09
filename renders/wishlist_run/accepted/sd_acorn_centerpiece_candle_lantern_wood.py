"""Open-frame oak post lantern with brass vent cap, ceramic pillar candle, and mini gourds."""
import sand3d as s3d

OAK = ("oak", "#6E4728")
BRASS = ("brass", "#C99A3B")
CERAMIC = ("ceramic", "#E8DEC8")
FLAME = ("light", "#FF9828")
GOURD = ("plastic", "#E66A1E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 340, 24), *OAK), z=0))
        for i, (px, py) in enumerate(((-130, -130), (130, -130), (-130, 130), (130, 130))):
            parts.append(s3d.at(s3d.material(s3d.box(f"lantern_post_{i}", 24, 24, 320), *OAK), x=px, y=py, z=24))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_top_frame", 300, 300, 24), *OAK), z=344))
        parts.append(s3d.at(s3d.material(s3d.cone("brass_vent_cap", 340, 112, d2=40), *BRASS), z=368))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillar_candle", 96, 180), *CERAMIC), z=24))
        parts.append(s3d.at(s3d.material(s3d.cone("candle_flame", 24, 48, d2=4), *FLAME), z=204))
        for i, (gx, gy) in enumerate(((-110, 0), (110, 0), (0, -110), (0, 110))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"mini_gourd_{i}", 64), *GOURD), x=gx, y=gy, z=24))
    return s3d.assembly("sd_acorn_centerpiece_candle_lantern_wood", *parts)
