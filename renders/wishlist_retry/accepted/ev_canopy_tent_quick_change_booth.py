"""Compact 1350x1350x2250 mm low-poly privacy dressing cube canopy tent."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
FABRIC = ("fabric", "#1E2228")
CURTAIN = ("fabric", "#2A2F38")


def build():
    parts = []
    # 4 corner steel posts (1320 mm tall)
    with s3d.facets(6):
        for name, px, py in [
            ("post_fl", -650, -650),
            ("post_fr", 650, -650),
            ("post_bl", -650, 650),
            ("post_br", 650, 650),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(name, 48, 1320), *STEEL), x=px, y=py, z=0))

    # Top perimeter steel frame beams at z=1320..1350
    parts.append(s3d.at(s3d.material(s3d.box("beam_front", 1340, 44, 36), *STEEL), y=-650, z=1314))
    parts.append(s3d.at(s3d.material(s3d.box("beam_back", 1340, 44, 36), *STEEL), y=650, z=1314))
    parts.append(s3d.at(s3d.material(s3d.box("beam_left", 44, 1260, 36), *STEEL), x=-650, z=1314))
    parts.append(s3d.at(s3d.material(s3d.box("beam_right", 44, 1260, 36), *STEEL), x=650, z=1314))

    # Pitched 4-facet pyramidal fabric roof (z=1350..2250)
    with s3d.facets(4):
        roof = s3d.material(s3d.cone("canopy_roof", 1908, 900, d2=0), *FABRIC)
        parts.append(s3d.at(roof, z=1350, rz=45))

    # 3 solid blackout fabric walls (left, right, back)
    parts.append(s3d.at(s3d.material(s3d.box("left_wall", 24, 1260, 1280), *CURTAIN), x=-640, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("right_wall", 24, 1260, 1280), *CURTAIN), x=640, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", 1260, 24, 1280), *CURTAIN), y=640, z=20))

    # Front split curtain panels (leaving 500 mm walk-through doorway)
    parts.append(s3d.at(s3d.material(s3d.box("front_curtain_left", 400, 24, 1280), *CURTAIN), x=-430, y=-640, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("front_curtain_right", 400, 24, 1280), *CURTAIN), x=430, y=-640, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("front_valance", 460, 24, 280), *CURTAIN), y=-640, z=1020))

    return s3d.assembly("ev_canopy_tent_quick_change_booth", *parts)
