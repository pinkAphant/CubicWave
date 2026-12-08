"""station_spill_kit_overpack_drum — 620x620x960 mm yellow hazmat fuel-spill kit drum.

Ribbed 65-gallon salvage drum with screw-on lid and sorbent pad stack inside.
"""
import sand3d as s3d

YELLOW = ("plastic", "#e4b424")
DARK = ("plastic", "#242628")
WHITE = ("plastic", "#e8e6dc")

DRUM_D = 620
DRUM_H = 880
LID_H = 80


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("salvage_drum_body", DRUM_D, DRUM_H), *YELLOW), z=0)
        lid = s3d.at(s3d.material(s3d.cylinder("screw_lid", DRUM_D, LID_H), *DARK), z=DRUM_H)
    ribs = []
    for i, zr in enumerate((120, 320, 520, 720)):
        with s3d.facets(12):
            rib = s3d.at(s3d.material(s3d.cylinder(f"drum_rib_{i}", DRUM_D + 20, 40), *YELLOW), z=zr)
        ribs.append(rib)
    # sorbent pad stack visible through the open lid
    pads = []
    for i in range(4):
        pad = s3d.at(s3d.material(s3d.box(f"sorbent_pad_{i}", 420, 420, 30), *WHITE), z=DRUM_H - 60 + i * 34)
        pads.append(pad)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(body, "+X+Z"), kind="revolute", axis="X", range=(0, 105))
    return s3d.assembly("station_spill_kit_overpack_drum", body, lid, *ribs, *pads)
