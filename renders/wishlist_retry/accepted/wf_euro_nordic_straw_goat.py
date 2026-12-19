"""Gavle-style braided straw Yule goat seated at z=0 with scarlet neck ribbons."""
import sand3d as s3d

OAK = ("oak", "#D6B262")
SCARLET = ("fabric", "#D62424")
DARK = ("walnut", "#3B2518")


def build():
    parts = []
    # Four seated straw legs at z=0
    with s3d.facets(6):
        for sx in (-1, 1):
            for sy in (-1, 1):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"front_leg_{sx}_{sy}", 72, 240), *OAK),
                    x=sx * 110,
                    y=-220 if sy < 0 else 220,
                    z=0,
                )
                parts.append(leg)

    # Bundled golden straw body & head
    body = s3d.at(
        s3d.material(s3d.box("goat_body", 320, 540, 320), *OAK),
        y=20,
        z=220,
    )
    head = s3d.at(
        s3d.material(s3d.box("goat_head", 200, 240, 220), *OAK),
        y=-260,
        z=480,
    )
    parts.extend([body, head])

    # Sweeping curved horns reaching z=1150 and total Y=860
    with s3d.facets(6):
        for sx in (-1, 1):
            horn = s3d.at(
                s3d.material(s3d.cone(f"goat_horn_{sx}", 48, 460, d2=12), *OAK),
                x=sx * 70,
                y=-220,
                z=690,
                rx=-24,
            )
            parts.append(horn)

    # Scarlet neck ribbons
    ribbon = s3d.at(
        s3d.material(s3d.box("scarlet_neck_ribbon", 240, 240, 48), *SCARLET),
        y=-180,
        z=440,
    )
    parts.append(ribbon)

    return s3d.assembly("wf_euro_nordic_straw_goat", *parts)
