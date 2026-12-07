"""Backless round counter-height oak kitchen bar stool 380x380x650mm, floor z=0."""
import sand3d as s3d

OAK = ("oak", "#A57848")


def build():
    p = []
    with s3d.facets(8):
        # four splayed round oak legs (feet at exact bbox corners)
        for sx, tx in ((-1, "l"), (1, "r")):
            for sy, ty in ((-1, "f"), (1, "b")):
                leg = s3d.wire(f"round_leg_{tx}{ty}", [
                    (sx * 173, sy * 173, 2.9), (sx * 100, sy * 100, 640)], 34)
                p.append(s3d.material(leg, *OAK))
        # four round perimeter footrest stretchers at z=220
        c = 154
        for a, b, tag in (((-c, -c), (c, -c), "f"), ((-c, c), (c, c), "b"),
                          ((-c, -c), (-c, c), "l"), ((c, -c), (c, c), "r")):
            bar = s3d.wire(f"stretcher_{tag}", [
                (a[0], a[1], 220), (b[0], b[1], 220)], 26)
            p.append(s3d.material(bar, *OAK))
    with s3d.facets(16):
        seat = s3d.material(s3d.cylinder("round_seat", 360, 38), *OAK)
        p.append(s3d.at(seat, z=612))
    s3d.chamfer(p[-1], 6, edges="all")
    return s3d.assembly("kitchen_bar_stool_round_oak", *p)
