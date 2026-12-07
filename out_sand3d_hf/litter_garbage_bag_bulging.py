"""litter_garbage_bag_bulging — 520x480x620 mm bulging black tied garbage bag.

Chunky faceted glossy charcoal slumped sack (facets(8) base sphere d=480) with 5
protruding angular hidden-rubbish lumps, pinched cinch neck tied with a red ribbon band,
and two floppy flared knot ears rising to z=620. Dynamic smashable prop (6 kg).
Materials: glossy_plastic, plastic.
"""
import sand3d as s3d

BAG = ("glossy_plastic", "#232326")
BAG2 = ("glossy_plastic", "#2e2e33")
TIE = ("plastic", "#b8242a")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "bag_body",
    "mass_kg": {"bag_body": 6.0},
    "root_extras": {"propRole": "litter_garbage_bag", "socketType": "prop", "contactDots": []},
}


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.sphere("bag_body", 480)
        parts.append(s3d.material(s3d.at(body, z=0), *BAG))
        # 5 angular hidden-rubbish lump bulges pressing against the skin
        lumps = [
            s3d.at(s3d.box("rubbish_lump_0", 170, 150, 160), x=-150, y=185, z=120),
            s3d.at(s3d.box("rubbish_lump_1", 160, 160, 170), x=140, y=-162, z=150, rz=-15),
            s3d.at(s3d.cylinder("rubbish_lump_2", 150, 190), x=-60, y=150, z=200, rx=25),
            s3d.at(s3d.box("rubbish_lump_3", 140, 150, 150), x=90, y=-155, z=180, rz=30),
            s3d.at(s3d.cylinder("rubbish_lump_4", 130, 170), x=-148, y=60, z=240, ry=20),
        ]
        for lump in lumps:
            parts.append(s3d.material(lump, *BAG2))
        # pinched cinch neck
        neck = s3d.cone("cinch_neck", 170, 90, d2=90)
        parts.append(s3d.material(s3d.at(neck, z=430), *BAG))
        # red ribbon tie band
        tie = s3d.torus("ribbon_tie", 96, 30)
        parts.append(s3d.material(s3d.at(tie, z=505), *TIE))
        # two floppy flared knot ears
        for sx, tag in ((-1, "l"), (1, "r")):
            ear = s3d.cone(f"knot_ear_{tag}", 110, 101, d2=50)
            parts.append(s3d.material(
                s3d.at(ear, x=sx * 55, z=516, rx=-sx * 15), *BAG))
    return s3d.assembly("litter_garbage_bag_bulging", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/litter_garbage_bag_bulging.glb")
