"""Round striped holiday hatbox gift with lift-off lid and ribbon rosette."""
import sand3d as s3d

FABRIC = ("fabric", "#FAF7F2")
RED = ("velvet", "#B82525")
GOLD = ("velvet", "#D4A843")


def build():
    with s3d.facets(8):
        box = s3d.cylinder("hatbox_drum", 260, 150)
        box = s3d.at(box, z=0)
        box = s3d.material(box, *FABRIC)

        stripes = []
        for i in range(8):
            stripe = s3d.at(s3d.box(f"hatbox_stripe_{i}", 12, 12, 150), x=0, y=126, z=0, rz=i * 45)
            stripes.append(s3d.material(stripe, *RED))

        lid = s3d.cylinder("hatbox_lid", 260, 40)
        lid = s3d.at(lid, z=150)
        lid = s3d.material(lid, *FABRIC)
        lid_trim = s3d.at(s3d.cylinder("hatbox_lid_trim", 260, 10), z=150)
        lid_trim = s3d.material(lid_trim, *RED)
        lid_group = s3d.group("hatbox_lid_group", lid, lid_trim)
        s3d.joint("lid_lift", lid_group, on=s3d.bbox(box, "+Z"), kind="prismatic", axis="Z", range=(0, 120))

        rosette = []
        for i in range(6):
            loop = s3d.at(s3d.box(f"hatbox_rosette_loop_{i}", 48, 24, 10), x=0, y=34, z=190, rz=i * 60)
            rosette.append(s3d.material(loop, *GOLD))
        knot = s3d.at(s3d.box("hatbox_rosette_knot", 24, 24, 20), z=190)
        knot = s3d.material(knot, *GOLD)

    return s3d.assembly("xmas_gift_hatbox_round_bow", box, *stripes, lid_group, *rosette, knot)
