"""Roasted Thanksgiving turkey on silver platter with carving set."""
import sand3d as s3d

CHROME = ("chrome", "#dce2e8")
PINE = ("pine", "#f0e6d2")
OAK = ("oak", "#a66838")
GREEN = ("plastic", "#2e9e4b")
STEEL = ("brushed_steel", "#c2c8ce")


def build():
    parts = []
    with s3d.facets(8):
        # Oval gadrooned silver platter at z=0
        platter = s3d.at(
            s3d.material(s3d.extrude("silver_platter", s3d.ellipse(460, 320), 24), *CHROME),
            z=0,
        )
        parts.append(platter)

        # Golden oak roast turkey body + wings + drumsticks with frills
        turkey_body = s3d.at(
            s3d.material(s3d.sphere("roast_turkey_body", 210), *OAK),
            x=-20,
            y=0,
            z=24,
        )
        parts.append(turkey_body)

        for side, sx in [("left", -1), ("right", 1)]:
            wing = s3d.at(
                s3d.material(s3d.sphere(f"turkey_wing_{side}", 76), *OAK),
                x=-20,
                y=sx * 88,
                z=68,
            )
            drum = s3d.at(
                s3d.material(s3d.cylinder(f"turkey_drumstick_{side}", 48, 110), *OAK),
                x=75,
                y=sx * 52,
                z=48,
                ry=65,
            )
            frill = s3d.at(
                s3d.material(s3d.sphere(f"drumstick_frill_{side}", 36), *PINE),
                x=155,
                y=sx * 52,
                z=88,
            )
            parts.extend([wing, drum, frill])

        # Parsley garnish sprigs
        for i, (px, py) in enumerate([(-160, -90), (-160, 90), (120, -110), (120, 110)]):
            sprig = s3d.at(
                s3d.material(s3d.box(f"parsley_sprig_{i}", 36, 24, 14), *GREEN),
                x=px,
                y=py,
                z=24,
            )
            parts.append(sprig)

        # Brushed steel carving fork & knife resting on platter rim
        knife = s3d.at(
            s3d.material(s3d.box("carving_knife", 180, 22, 10), *STEEL),
            x=0,
            y=-132,
            z=24,
        )
        fork = s3d.at(
            s3d.material(s3d.box("carving_fork", 180, 18, 10), *STEEL),
            x=0,
            y=132,
            z=24,
        )
        parts.extend([knife, fork])

    return s3d.assembly("thx_turkey_platter_carving", *parts)
