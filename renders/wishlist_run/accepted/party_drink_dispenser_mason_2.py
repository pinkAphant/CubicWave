"""Double glass beverage dispenser on black iron stand, 380x210x440 mm."""
import sand3d as s3d

STEEL = ("steel", "#1e2226")
GLASS = ("glass", "#e6f4f8")
LEMON = ("glass", "#facc15")
PUNCH = ("glass", "#ec4899")


def build():
    parts = []
    # twin-ring stand: two side plates + cradle rails
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"stand_side_{sx}", 16, 200, 120), *STEEL), x=sx * 182, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_f", 380, 16, 16), *STEEL), y=-97, z=104))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_rail_b", 380, 16, 16), *STEEL), y=97, z=104))
    parts.append(s3d.at(s3d.material(s3d.box("cradle_mid", 380, 16, 16), *STEEL), z=104))

    with s3d.facets(8):
        for sx, liq, tag in ((-1, LEMON, "lemonade"), (1, PUNCH, "punch")):
            jar = s3d.at(s3d.material(s3d.cylinder(f"jar_{tag}", 150, 240), *GLASS), x=sx * 95, z=120)
            fill = s3d.at(s3d.material(s3d.cylinder(f"fill_{tag}", 134, 190), *liq), x=sx * 95, z=126)
            lid = s3d.at(s3d.material(s3d.cylinder(f"lid_{tag}", 156, 16), *GLASS), x=sx * 95, z=360)
            knob = s3d.at(s3d.material(s3d.cylinder(f"lid_knob_{tag}", 40, 24), *GLASS), x=sx * 95, z=376)
            spigot = s3d.at(s3d.material(s3d.cylinder(f"spigot_{tag}", 24, 60), *STEEL), x=sx * 95, y=-70, z=150, rx=90)
            parts += [jar, fill, lid, knob, spigot]
    return s3d.assembly("party_drink_dispenser_mason_2", *parts)
