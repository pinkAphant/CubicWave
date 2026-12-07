"""Ornate 3-branch aged brass tabletop candelabra (310x120x360 mm)."""
import sand3d as s3d

BRASS = ("brass", "#CCA046")
CREAM = ("velvet", "#EFE6CE")
FLAME = ("light", "#FFCE4F")


def build():
    parts = []
    with s3d.facets(6):
        foot1 = s3d.at(s3d.cylinder("foot_step_low", 134, 20), z=0)
        parts.append(s3d.material(foot1, *BRASS))
        foot2 = s3d.at(s3d.cylinder("foot_step_high", 88, 18), z=20)
        parts.append(s3d.material(foot2, *BRASS))
        # baluster central column
        col_prof = s3d.poly([(30, 38), (22, 52), (36, 90), (20, 140), (30, 180), (18, 215), (18, 250)])
        column = s3d.revolve("baluster_column", col_prof)
        parts.append(s3d.material(column, *BRASS))
        # center candle
        bob0 = s3d.at(s3d.cylinder("center_bobeche", 56, 10), z=250)
        parts.append(s3d.material(bob0, *BRASS))
        cand0 = s3d.at(s3d.cylinder("center_candle", 28, 84), z=260)
        parts.append(s3d.material(cand0, *CREAM))
        fl0 = s3d.at(s3d.sphere("center_flame", 20), z=340)
        parts.append(s3d.material(fl0, *FLAME))
        # symmetrical side branches: horizontal run + vertical riser
        for sx in (-1, 1):
            run = s3d.at(s3d.cylinder(f"branch_run_{sx}", 16, 140), x=sx * 13, z=235, ry=90 * sx)
            parts.append(s3d.material(run, *BRASS))
            riser = s3d.at(s3d.cylinder(f"branch_riser_{sx}", 15, 62), x=sx * 140, z=232)
            parts.append(s3d.material(riser, *BRASS))
            bob = s3d.at(s3d.cylinder(f"side_bobeche_{sx}", 34, 10), x=sx * 140, z=282)
            parts.append(s3d.material(bob, *BRASS))
            candle = s3d.at(s3d.cylinder(f"side_candle_{sx}", 26, 68), x=sx * 140, z=286)
            parts.append(s3d.material(candle, *CREAM))
            flame = s3d.at(s3d.sphere(f"side_flame_{sx}", 18), x=sx * 140, z=342)
            parts.append(s3d.material(flame, *FLAME))
    return s3d.assembly("decor_candelabra_3arm", *parts)
