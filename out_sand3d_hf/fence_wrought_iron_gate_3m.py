"""Grand civic park double wrought-steel entrance gate between concrete piers on
C12 3000mm span at z=0 (3000x420x2200mm). Concrete-and-marble piers with brass
lantern globes flank a 2160mm opening; two arched black spearhead gate leaves
with brass scroll rings on gate_left_hinge (0..110) / gate_right_hinge
(-110..0) revolute Z joints.
"""
import math

import sand3d as s3d

CONC = ("concrete", "#8E8A82")
MARBLE = ("marble", "#D9D4C8")
BLACK = ("painted_metal", "#1E2226")
BRASS = ("brass", "#D8A84E")
LIGHT = ("light", "#FFBF4D")

PIECE_META = {"mass_kg": {"gate_left_hinge": 55.0, "gate_right_hinge": 55.0}}

ARCH = ((-515, 1560), (-170, 1670), (170, 1780), (515, 1880))


def leaf(prefix, xc, m):
    """Arched spearhead leaf centred at xc; m=+1 arch rises toward +X."""
    parts = []
    with s3d.facets(8):
        # hinge-side (outer) stile shorter, meeting stile taller
        parts.append(s3d.material(
            s3d.at(s3d.cylinder(f"{prefix}_stile_out", 40, 1500),
                   x=xc - m * 515, z=60), *BLACK))
        parts.append(s3d.material(
            s3d.at(s3d.cylinder(f"{prefix}_stile_in", 40, 1820),
                   x=xc + m * 515, z=60), *BLACK))
        for zc, tag in ((96, "bot"), (576, "mid")):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"{prefix}_rail_{tag}", 32, 1070),
                       x=xc - 535, z=zc, ry=90), *BLACK))
        # vertical pickets with spearhead finials, heights follow the arch
        for k in range(5):
            xl = -360 + k * 180
            frac = (xl * m + 515) / 1030.0
            hp = 1440 + int(360 * frac)
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"{prefix}_picket_{k}", 20, hp),
                       x=xc + xl, z=60), *BLACK))
            parts.append(s3d.material(
                s3d.at(s3d.cone(f"{prefix}_spear_{k}", 44, 90),
                       x=xc + xl, z=60 + hp), *BLACK))
        # arched top rail: three segments stepping up toward the meeting side
        for s in range(3):
            (x0, z0), (x1, z1) = ARCH[s], ARCH[s + 1]
            dx, dz = m * (x1 - x0), z1 - z0
            ln = int(math.hypot(dx, dz))
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_arch_{s}", 32, ln),
                x=xc + m * x0, z=z0, ry=math.degrees(math.atan2(dx, dz))), *BLACK))
        # brass scroll rings interlocking the pickets
        for j, xo in enumerate((-240, 240)):
            with s3d.facets(6):
                parts.append(s3d.material(
                    s3d.at(s3d.torus(f"{prefix}_scroll_{j}", 140, 24),
                           x=xc + xo, y=0, z=330, rx=90), *BRASS))
    return parts


def build():
    parts = []
    posts = {}
    for sx, tag in ((-1, "w"), (1, "e")):
        posts[tag] = s3d.material(
            s3d.at(s3d.box(f"pier_{tag}", 420, 420, 1900),
                   x=sx * 1290, z=0), *CONC)
        parts.append(posts[tag])
        parts.append(s3d.material(
            s3d.at(s3d.box(f"pier_cap_{tag}", 420, 420, 60),
                   x=sx * 1290, z=1900), *MARBLE))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"lantern_base_{tag}", 140, 140, 60),
                   x=sx * 1290, z=1960), *BRASS))
        with s3d.facets(6):
            parts.append(s3d.material(
                s3d.at(s3d.sphere(f"lantern_globe_{tag}", 180),
                       x=sx * 1290, z=2020), *LIGHT))

    gate_l = s3d.group("gate_left_leaf", *leaf("leaf_l", -550, 1))
    s3d.joint("gate_left_hinge", gate_l, on=s3d.bbox(posts["w"], "+X"),
              kind="revolute", axis="Z", range=(0, 110))
    parts.append(gate_l)

    right_parts = leaf("leaf_r", 550, -1)
    right_parts.append(s3d.material(
        s3d.at(s3d.box("center_latch", 100, 20, 40), x=0, y=0, z=900), *BRASS))
    gate_r = s3d.group("gate_right_leaf", *right_parts)
    s3d.joint("gate_right_hinge", gate_r, on=s3d.bbox(posts["e"], "-X"),
              kind="revolute", axis="Z", range=(-110, 0))
    parts.append(gate_r)

    return s3d.assembly("fence_wrought_iron_gate_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_wrought_iron_gate_3m.glb")
