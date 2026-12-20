"""Elevated bamboo double-bowl dog feeding station with kibble and water."""
import sand3d as s3d

OAK = ("oak", "#C6935A")
CHROME = ("chrome", "#DCE2E8")
KIBBLE = ("bark", "#6E4427")
WATER = ("water", "#B8ECFA")

WIDTH = 480
DEPTH = 240
HEIGHT = 210


def build():
    parts = []
    # Four angled oak legs (z=0..140)
    with s3d.facets(8):
        for lx in (-200, 200):
            for ly in (-80, 80):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"stand_leg_{lx}_{ly}", 26, 140), *OAK),
                    x=lx,
                    y=ly,
                    z=0,
                )
                parts.append(leg)

    # Oak platform deck (z=140..160)
    deck = s3d.at(
        s3d.material(s3d.box("feeder_platform", WIDTH, DEPTH, 20), *OAK),
        z=140,
    )
    parts.append(deck)

    # Two recessed chrome stainless bowls (z=160..210)
    with s3d.facets(8):
        for bx in (-120, 120):
            bowl_outer = s3d.at(
                s3d.material(s3d.cylinder(f"bowl_outer_{bx}", 160, 50), *CHROME),
                x=bx,
                y=0,
                z=160,
            )
            bowl_cut = s3d.at(
                s3d.cylinder(f"bowl_cut_{bx}", 136, 40),
                x=bx,
                y=0,
                z=172,
            )
            bowl = s3d.cut(bowl_outer, bowl_cut)
            parts.append(bowl)

    with s3d.facets(8):
        kibble = s3d.at(
            s3d.material(s3d.cylinder("kibble_fill", 132, 24), *KIBBLE),
            x=-120,
            y=0,
            z=172,
        )
        water = s3d.at(
            s3d.material(s3d.cylinder("water_fill", 132, 28), *WATER),
            x=120,
            y=0,
            z=172,
        )
        parts.extend([kibble, water])

    return s3d.assembly("pet_dog_feeder_raised_double", *parts)
