"""Compact tabletop 2-step oak ofrenda shrine with brass frame, candles, and marigolds."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
BRASS = ("brass", "#D8A84E")
CANDLE = ("light", "#FFB84D")
MARIGOLD = ("plastic", "#F5921D")


def build():
    parts = []
    # 2-step oak box shrine (540 x 320 x 480)
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_step_1", 540, 320, 140), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_step_2", 420, 220, 140), *OAK), y=40, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("ofrenda_top_shelf", 320, 160, 24), *OAK), y=60, z=280))

    # Brass photo frame on top shelf
    parts.append(s3d.at(s3d.material(s3d.box("brass_frame", 140, 16, 176), *BRASS), y=90, z=304))

    # Two tea candles on step 1
    with s3d.facets(8):
        for cx in (-180, 180):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"candle_{cx}", 44, 64), *CANDLE), x=cx, y=-110, z=140))

    # Marigold garland draped across front of step 2
    with s3d.facets(6):
        for i, mx in enumerate((-140, -70, 0, 70, 140)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 48), *MARIGOLD), x=mx, y=-74, z=220))

    return s3d.assembly("wf_ddlm_ofrenda_tabletop_mini", *parts)
