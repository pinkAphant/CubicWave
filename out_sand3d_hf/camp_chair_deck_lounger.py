"""camp_chair_deck_lounger — 660x1040x880 mm striped-fabric folding timber deck sling chair.

Crossed 45x24 birch rails pinned with brass bolts resting at z=0, notched rear
recline prop strut, and a taut blue/cream striped fabric sling running from the
front dowel (z=360) up over the top rail (z=860). Dynamic physics prop (5 kg).
"""
import sand3d as s3d

BIRCH = ("birch", "#C8A97E")
BRASS = ("brass", "#D8A84E")
BLUE = ("fabric", "#3E6CA8")
CREAM = ("fabric", "#EFE6D0")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "frame_rail_front_west",
    "mass_kg": {"frame_rail_front_west": 5.0},
    "root_extras": {"propRole": "camp_chair", "socketType": "seat", "contactDots": []},
}


def sling_profile():
    # (world y, world z): taut band from the front dowel up over the top rail
    return s3d.poly([(260, 390), (60, 440), (-60, 600), (-90, 872),
                     (-90, 850), (-60, 578), (60, 418), (260, 368)])


def build():
    parts = []

    # crossed side rails: front pair inboard, rear pair outboard
    for side, xc in (("west", -292), ("east", 292)):
        front = s3d.box(f"frame_rail_front_{side}", 24, 45, 1022)
        front = s3d.at(front, rx=34, x=xc, y=501, z=13)
        parts.append(s3d.material(front, *BIRCH))
    for side, xc in (("west", -318), ("east", 318)):
        rear = s3d.box(f"frame_rail_rear_{side}", 24, 45, 980)
        rear = s3d.at(rear, rx=-44, x=xc, y=-504, z=16)
        parts.append(s3d.material(rear, *BIRCH))

    # brass pivot bolts through both rail pairs at the crossing (y=92, z=632)
    with s3d.facets(12):
        for side, x0 in (("west", -326), ("east", 282)):
            pin = s3d.cylinder(f"pivot_bolt_{side}", 22, 44)
            pin = s3d.at(pin, ry=90, x=x0, y=92, z=632)
            parts.append(s3d.material(pin, *BRASS))

        # front dowel (z=360) and top rail (z=860) sling anchors
        dowel = s3d.cylinder("front_dowel", 36, 640)
        dowel = s3d.at(dowel, ry=90, x=-320, y=254, z=380)
        parts.append(s3d.material(dowel, *BIRCH))
        toprail = s3d.cylinder("top_rail", 40, 640)
        toprail = s3d.at(toprail, ry=90, x=-320, y=-70, z=860)
        parts.append(s3d.material(toprail, *BIRCH))

    # notched rear recline prop strut leaning back onto the rear rails
    prop = s3d.box("recline_prop_strut", 620, 36, 760)
    prop = s3d.at(prop, rx=-32, x=0, y=-260, z=10)
    parts.append(s3d.material(prop, *BIRCH))

    # striped fabric sling: alternating blue/cream bands across the width
    for i, xc in enumerate(range(-270, 271, 90)):
        band = s3d.extrude(f"sling_band_{i}", sling_profile(), 90)
        band = s3d.at(band, rx=90, rz=90, x=xc - 45, y=0, z=0)
        parts.append(s3d.material(band, *(BLUE if i % 2 == 0 else CREAM)))

    return s3d.assembly("camp_chair_deck_lounger", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_chair_deck_lounger.glb")
