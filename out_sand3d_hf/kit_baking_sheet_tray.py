"""Rimmed aluminium rectangular baking sheet pan (420 x 300 x 24 mm).

Solid 12 mm thick base slab at z=0 surrounded by four 14 mm wide x 12 mm high
perimeter rim rails with chamfered outer corners and subtle recessed interior.
"""
import sand3d as s3d

ALUMINIUM = ("aluminium", "#CFD4DA")


def build():
    base = s3d.material(s3d.at(s3d.box("baking_sheet", 420, 300, 12), z=0),
                        *ALUMINIUM)
    rails = []
    for name, w, y in (("rim_front", 420, -105), ("rim_back", 420, 105),
                       ("rim_left", 105, -75), ("rim_right", 105, 75)):
        rail = s3d.material(s3d.at(s3d.box(name, w, 14, 12), y=y, z=12),
                            *ALUMINIUM)
        s3d.chamfer(rail, 2, "top side")
        rails.append(rail)
    rim = s3d.join(rails[0], *rails[1:])
    # recessed interior of the rim
    rim = s3d.cut(rim, s3d.at(s3d.box("rim_recess", 394, 274, 14), z=14))
    return s3d.assembly("kit_baking_sheet_tray", base, rim)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_baking_sheet_tray.glb")
