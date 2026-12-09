"""Mississippi paddlewheel steamboat parade float with twin smokestacks."""
import sand3d as s3d

CREAM = ("painted_metal", "#F2EBE0")
RED = ("painted_metal", "#C9342C")
GOLD = ("painted_metal", "#E0B43E")
TEAK = ("walnut", "#6E4226")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Main hull base seated at z=0
    hull = s3d.at(s3d.material(s3d.box("float_hull", 3000, 1250, 420), *CREAM), z=0)
    parts.append(hull)

    # Tiered deckhouse
    deck1 = s3d.at(s3d.material(s3d.box("deckhouse_lower", 2200, 1050, 480), *CREAM), x=-150, z=420)
    deck2 = s3d.at(s3d.material(s3d.box("deckhouse_upper", 1600, 820, 420), *CREAM), x=-250, z=900)
    roof = s3d.at(s3d.material(s3d.box("deckhouse_roof", 2400, 1150, 80), *RED), x=-150, z=1320)
    parts.extend([deck1, deck2, roof])

    # Twin smokestacks
    for i, sx in enumerate((350, 750)):
        stack = s3d.at(s3d.material(s3d.box(f"smokestack_{i}", 220, 220, 650), *RED), x=sx, z=1400)
        cap = s3d.at(s3d.material(s3d.box(f"smokestack_cap_{i}", 260, 260, 60), *GOLD), x=sx, z=2050)
        parts.extend([stack, cap])

    # Red rear paddlewheel (spans y=-625..+625 = 1250 mm)
    with s3d.facets(12):
        wheel = s3d.at(
            s3d.material(s3d.cylinder("paddlewheel", 1100, 180), *RED),
            x=1150,
            y=-90,
            z=550,
            rx=90,
        )
        parts.append(wheel)

    return s3d.assembly("wf_carnival_float_riverboat", *parts)
