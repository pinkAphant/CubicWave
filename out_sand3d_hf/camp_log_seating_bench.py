"""camp_log_seating_bench — 1800x420x460 mm rustic split-log campfire bench.

Twin 8-facet bark stump legs (d=340 at x=+-620) carry a heavy half-split log
seat slab with a curved bark underside and a flat planed pine top at z=460,
notched cleanly onto the stumps. Materials: bark, pine.
"""
import sand3d as s3d

BARK = ("bark", "#5A4430")
PINE = ("pine", "#D9B77C")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "seat_slab",
    "mass_kg": {"seat_slab": 55.0},
    "root_extras": {"propRole": "log_bench", "socketType": "seat", "contactDots": []},
}


def build():
    parts = []

    # twin stump legs
    stumps = []
    for side, xc in (("west", -620), ("east", 620)):
        with s3d.facets(8):
            stump = s3d.cylinder(f"stump_{side}", 340, 320)
        stump = s3d.at(stump, rz=12 if side == "west" else 40, x=xc, z=0)
        s3d.material(stump, *BARK)
        stumps.append(stump)

    # half-split log seat slab, cut in the local frame (axis +Z, radial x/y):
    # after ry=90 world z = 490 - local_x and world x = local_z - 900.
    with s3d.facets(32):
        slab = s3d.cylinder("seat_slab", 436, 1800)
    # flatten the top: keep local x in [46, 210] (world z 280..444)
    slab = s3d.cut(slab, s3d.at(s3d.box("slab_top_cut", 452, 500, 1900), x=-174, z=-50))
    # notches underneath that seat astride the stumps (world x = +-620)
    for side, zc in (("west", 280), ("east", 1520)):
        notch = s3d.at(s3d.box(f"notch_{side}", 40, 360, 360), x=200, y=0, z=zc - 180)
        slab = s3d.cut(slab, notch)
    slab = s3d.at(slab, ry=90, x=-900, y=0, z=498)
    s3d.material(slab, *BARK)

    # flat planed pine top face
    top = s3d.box("seat_pine_top", 1780, 300, 20)
    top = s3d.at(top, x=0, y=0, z=440)
    s3d.material(top, *PINE)

    return s3d.assembly("camp_log_seating_bench", *stumps, slab, top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_log_seating_bench.glb")
