"""Jointed sheer and blackout curtain packs for a 3 m authored window.

The 5700 mm rail fits inside a 6 m room bay.  Closed panels cover X=-1475..1475;
at the 1350 mm joint limit they stack entirely outside the glazing while staying
inside X=+/-2850, so neither wall nor furniture is crossed.
"""
import sand3d as s3d

METAL = ("aluminium", "#b8c2c6")


def curtain(kind="blackout"):
    color = "#e8e1cf" if kind == "sheer" else "#314d60"
    opacity = 0.42 if kind == "sheer" else 1.0
    fabric = ("fabric", color)
    rail = s3d.material(s3d.at(s3d.box("curtain_rail", 5700, 100, 100), z=2200), *METAL)
    finials = [s3d.material(s3d.at(s3d.box(f"curtain_finial_{side}", 100, 160, 160),
                                   x=x, z=2120), *METAL) for side, x in (("left", -2800), ("right", 2800))]
    panels = []
    for side, sign in (("left", -1), ("right", 1)):
        folds = []
        for i in range(10):
            # Left covers -1475..-25, right covers 25..1475 at rest.
            x = sign * (25 + 72.5 + 145 * i)
            fold = s3d.material(s3d.at(
                s3d.box(f"curtain_{side}_fold_{i}", 145, 30, 2100),
                x=x, y=45 if i % 2 else -45, z=0,
            ), *fabric, opacity=opacity, roughness=0.95)
            folds.append(fold)
        panels.append(s3d.group(f"curtain_{side}_panel", *folds))
    s3d.joint(f"curtain_{kind}_left", panels[0], on=s3d.bbox(rail, "-X-Z"),
              kind="prismatic", axis="-X", range=(0, 1350))
    s3d.joint(f"curtain_{kind}_right", panels[1], on=s3d.bbox(rail, "+X-Z"),
              kind="prismatic", axis="X", range=(0, 1350))
    return s3d.assembly(f"c12_curtain_{kind}_3m", rail, *finials, *panels)
