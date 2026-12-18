"""Radio-controlled pond racing yacht on a walnut display cradle (480x140x680 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
HULL_WHITE = ("glossy_plastic", "#F4F4F0")
HULL_BLUE = ("glossy_plastic", "#2357A8")
ALU = ("aluminium", "#C8D0D8")
SAIL = ("fabric", "#F8F8F6")


def build():
    parts = []
    # Walnut display cradle: base bar + two angled support blocks
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 480, 140, 24), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_cradle_f", 36, 100, 110), *WALNUT), x=-140, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("stand_cradle_b", 36, 100, 110), *WALNUT), x=140, z=24))

    # Sleek hull: blue lower hull + white upper hull (overlapping, not coplanar)
    parts.append(s3d.at(s3d.material(s3d.box("hull_blue", 420, 110, 56), *HULL_BLUE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("hull_white", 400, 100, 52), *HULL_WHITE), z=170))

    # Aluminium mast + boom
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast", 14, 460), *ALU), x=-40, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("boom", 220, 12, 12), *ALU), x=70, z=230))

    # Fabric mainsail (tall triangle) + jib
    parts.append(s3d.at(s3d.material(s3d.box("mainsail", 12, 120, 340), *SAIL), x=-40, z=240))
    parts.append(s3d.at(s3d.material(s3d.box("jib", 12, 90, 220), *SAIL), x=-160, z=220))

    return s3d.assembly("hobby_rc_sailboat_pond_stand", *parts)
