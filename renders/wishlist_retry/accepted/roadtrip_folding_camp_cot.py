"""Folding aluminum-leg army camp cot with taut canvas sleeping deck."""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
CANVAS = ("fabric", "#5D6648")


def build():
    parts = []
    # 4 folding X-legs (z=0..240)
    with s3d.facets(8):
        for sx in (-320, 320):
            for sy in (-820, 820):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"xleg_{sx}_{sy}", 24, 280), *ALU), x=sx, y=sy, z=120, rx=45))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"xleg_b_{sx}_{sy}", 24, 280), *ALU), x=sx, y=sy, z=120, rx=-45))

    # Side rails (z=240..280)
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_{sx}", 40, 1940, 40), *ALU), x=sx, z=240))

    # Taut canvas sleeping deck (z=280..300)
    parts.append(s3d.at(s3d.material(s3d.box("canvas_deck", 680, 1860, 20), *CANVAS), z=280))

    # Rolled pillow at head end (z=300..440)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pillow_roll", 140, 480), *CANVAS), x=-240, y=720, z=370, ry=90))

    return s3d.assembly("roadtrip_folding_camp_cot", *parts)
