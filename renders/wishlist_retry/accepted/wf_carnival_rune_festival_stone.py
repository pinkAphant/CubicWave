"""Carved Nordic standing runestone with painted red serpent knotwork."""
import sand3d as s3d

GRANITE = ("concrete", "#7A7D80")
RED = ("painted_metal", "#B82020")


def build():
    parts = []
    with s3d.facets(8):
        plinth = s3d.chamfer(s3d.box("stone_plinth", 680, 380, 120), 20)
        parts.append(s3d.material(plinth, *GRANITE))
        slab = s3d.at(s3d.chamfer(s3d.box("runestone_slab", 540, 180, 1330), 30), z=120)
        parts.append(s3d.material(slab, *GRANITE))
        # Painted red serpent knotwork bars on front (-Y) and back (+Y)
        for side, sy in (("front", -96), ("back", 96)):
            for i, z in enumerate((340, 620, 900, 1180)):
                bar = s3d.at(s3d.box(f"knot_{side}_{i}", 320, 16, 48), y=sy, z=z)
                parts.append(s3d.material(bar, *RED))
            # Vertical serpent spine
            spine = s3d.at(s3d.box(f"spine_{side}", 48, 16, 980), y=sy, z=320)
            parts.append(s3d.material(spine, *RED))
    return s3d.assembly("wf_carnival_rune_festival_stone", *parts)
