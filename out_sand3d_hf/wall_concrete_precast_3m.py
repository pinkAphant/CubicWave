"""wall_concrete_precast_3m — 3000x340x2600 mm C12 industrial precast concrete perimeter wall.

Two grooved concrete H-column piers (340x340x2600 at x=+-1330), a thick base plinth beam
(z=0..300), four stacked recessed horizontal ribbed concrete wall slabs (2400x200x540)
slotted into the pier grooves up to z=2460, and a sloped rain coping cap to z=2600.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9a9da1")
CONCRETE_D = ("concrete", "#84878b")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "pier_west",
    "mass_kg": {"pier_west": 900.0},
    "root_extras": {"propRole": "compound_wall", "socketType": "wall", "contactDots": []},
}


def pier(name, xc):
    p = s3d.box(name, 340, 340, 2600)
    groove = s3d.at(s3d.box(f"{name}_groove_tool", 60, 208, 2200), x=-145 if xc > 0 else 145, z=280)
    return s3d.material(s3d.at(s3d.cut(p, groove), x=xc, z=0), *CONCRETE)


def coping_profile():
    return s3d.poly([(-170, 0), (170, 0), (170, 40), (0, 140), (-170, 40)])


def build():
    parts = [pier("pier_west", -1330), pier("pier_east", 1330)]
    parts.append(s3d.material(s3d.at(s3d.box("plinth_beam", 2320, 300, 300), z=0), *CONCRETE_D))
    # four stacked ribbed slabs slotted into the pier grooves
    for i in range(4):
        z0 = 300 + i * 540
        parts.append(s3d.material(s3d.at(s3d.box(f"wall_slab_{i}", 2400, 200, 540), z=z0), *CONCRETE))
        for face, yc in (("f", -108), ("b", 108)):
            for r, zr in enumerate((z0 + 120, z0 + 300)):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"slab_{i}_rib_{face}{r}", 2312, 16, 60), y=yc, z=zr), *CONCRETE_D))
    # sloped rain coping between the pier tops
    cap = s3d.extrude("rain_coping", coping_profile(), 2320)
    parts.append(s3d.material(s3d.at(cap, rx=90, rz=90, x=-1160, y=0, z=2460), *CONCRETE_D))
    return s3d.assembly("wall_concrete_precast_3m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/wall_concrete_precast_3m.glb")
