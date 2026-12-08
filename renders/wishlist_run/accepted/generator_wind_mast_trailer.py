"""Towable tilt-up wind-turbine mast trailer with 3-blade rotor."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
BRUSHED = ("brushed_steel", "#969CA2")
PLASTIC = ("plastic", "#E4E2DA")
RUBBER = ("rubber", "#222428")


def build():
    parts = []
    # Wheeled trailer chassis (1450 x 2350 x 260)
    with s3d.facets(8):
        for sx in (-640, 640):
            wheel = s3d.at(s3d.cylinder(f"trailer_wheel_{sx}", 260, 90), x=sx - 45, y=-680, z=130, ry=90)
            parts.append(s3d.material(wheel, *RUBBER))
        tongue = s3d.at(s3d.box("trailer_tongue", 60, 620, 60), y=-1025, z=140)
        parts.append(s3d.material(tongue, *STEEL))
        jack = s3d.at(s3d.cylinder("tongue_jack", 44, 140), y=-1240, z=0)
        parts.append(s3d.material(jack, *STEEL))

    deck = s3d.at(s3d.box("trailer_deck", 1450, 1700, 120), y=120, z=140)
    parts.append(s3d.material(deck, *STEEL))

    # Hydraulic tilt cylinder
    with s3d.facets(8):
        cyl = s3d.at(s3d.cylinder("tilt_cylinder", 90, 680), x=0, y=-420, z=260, rx=-28)
        parts.append(s3d.material(cyl, *BRUSHED))

    # Brushed-steel lattice mast (z=260..2420)
    for mx in (-160, 160):
        for my in (-160, 160):
            strut = s3d.at(s3d.box(f"mast_strut_{mx}_{my}", 44, 44, 2160), x=mx, y=my + 120, z=260)
            parts.append(s3d.material(strut, *BRUSHED))
    for bz in (680, 1180, 1680, 2180):
        brace_f = s3d.at(s3d.box(f"mast_brace_f_{bz}", 360, 32, 32), y=-40, z=bz)
        brace_b = s3d.at(s3d.box(f"mast_brace_b_{bz}", 360, 32, 32), y=280, z=bz)
        parts.extend([s3d.material(brace_f, *BRUSHED), s3d.material(brace_b, *BRUSHED)])

    # Nacelle + 3-blade rotor (top at z=2650)
    nacelle = s3d.at(s3d.box("nacelle", 260, 420, 220), y=120, z=2320)
    parts.append(s3d.material(nacelle, *STEEL))

    with s3d.facets(8):
        hub = s3d.at(s3d.cylinder("rotor_hub", 160, 140), y=-160, z=2430, rx=90)
        parts.append(s3d.material(hub, *BRUSHED))

    for i, ang in enumerate((0, 120, 240)):
        blade = s3d.at(
            s3d.box(f"rotor_blade_{i}", 110, 24, 460),
            y=-220,
            z=2430,
            ry=ang,
        )
        parts.append(s3d.material(blade, *PLASTIC))

    return s3d.assembly("generator_wind_mast_trailer", *parts)
