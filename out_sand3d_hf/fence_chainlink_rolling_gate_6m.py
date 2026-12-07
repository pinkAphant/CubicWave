"""C12 6000mm industrial rolling cantilever chainlink driveway gate at z=0
(6000x320x2450mm). Concrete-embedded V-track, twin guide-roller receiver posts
with rubber rollers and yellow warning stripes, and a 5700mm rolling steel-frame
mesh leaf with V-groove wheels on joint gate_slide (prismatic X, 0..5200 mm).
"""
import math

import sand3d as s3d

STEEL = ("steel", "#9AA3AB")
CONC = ("concrete", "#8E8A82")
RUBBER = ("rubber", "#26262A")
YELLOW = ("painted_metal", "#F2C500")

PIECE_META = {"mass_kg": {"gate_slide": 240.0}}


def mesh_xz(parts, prefix, x0, x1, z0, z1, mat, pitch=420, t=16, y=0):
    r2 = math.sqrt(2.0)
    i = 0
    k = math.ceil((x0 - z1) / pitch) * pitch
    while k <= x1 - z0:
        xa, xb = max(x0, z0 + k), min(x1, z1 + k)
        if xb - xa >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_a{i}", t, int((xb - xa) * r2)),
                x=int(xa), y=y, z=int(xa - k), ry=45), *mat))
            i += 1
        k += pitch
    j = 0
    m = math.ceil((x0 + z0) / pitch) * pitch
    while m <= x1 + z1:
        xa, xb = max(x0, m - z1), min(x1, m - z0)
        if xb - xa >= 60:
            parts.append(s3d.material(s3d.at(
                s3d.cylinder(f"{prefix}_b{j}", t, int((xb - xa) * r2)),
                x=int(xa), y=y, z=int(m - xa), ry=135), *mat))
            j += 1
        m += pitch


def build():
    parts = []
    # concrete-embedded track bed and steel V-rail between the receiver posts
    track = s3d.material(s3d.at(s3d.box("track_bed", 5760, 320, 40), x=0, z=0), *CONC)
    parts.append(track)
    parts.append(s3d.material(
        s3d.at(s3d.box("v_track_rail", 5760, 60, 24), x=0, y=0, z=40), *STEEL))
    # twin guide-roller receiver posts with rollers and warning stripes
    for sx, tag in ((-1, "w"), (1, "e")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"receiver_post_{tag}", 120, 120, 2450),
                   x=sx * 2940, z=0), *STEEL))
        for j, zr in enumerate((400, 2200)):
            with s3d.facets(6):
                parts.append(s3d.material(
                    s3d.at(s3d.cylinder(f"guide_roller_{tag}_{j}", 90, 60),
                           x=sx * 2940, y=60, z=zr, rx=-90), *RUBBER))
        for j, zr in enumerate((700, 900, 1100)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"warn_stripe_{tag}_{j}", 120, 8, 90),
                       x=sx * 2940, y=-64, z=zr), *YELLOW))

    # --- rolling gate leaf: 5700 wide frame, mesh, wheels, barbed top rail ---
    leaf = []
    with s3d.facets(6):
        for sx in (-1, 1):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"leaf_stile_{'w' if sx < 0 else 'e'}",
                                    60, 2180), x=sx * 2820, z=140), *STEEL))
        for zc, tag in ((2290, "top"), (170, "bot")):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"leaf_rail_{tag}", 52, 5700),
                       x=-2850, z=zc, ry=90), *STEEL))
        leaf.append(s3d.material(
            s3d.at(s3d.cylinder("barb_rail", 16, 5700),
                   x=-2850, z=2328, ry=90), *STEEL))
    for j, xw in enumerate((-2400, -800, 800, 2400)):
        with s3d.facets(6):
            leaf.append(s3d.material(
                s3d.at(s3d.cylinder(f"vgroove_wheel_{j}", 160, 50),
                       x=xw, y=-25, z=120, rx=-90), *STEEL))
        leaf.append(s3d.material(
            s3d.at(s3d.box(f"wheel_bracket_{j}", 60, 40, 80),
                   x=xw, y=0, z=160), *STEEL))
    for j in range(8):
        leaf.append(s3d.material(s3d.at(
            s3d.box(f"barb_{j}", 12, 12, 70), x=-2640 + j * 720, z=2328,
            ry=35 if j % 2 == 0 else -35), *STEEL))
    with s3d.facets(4):
        mesh_xz(leaf, "leaf_mesh", -2850, 2850, 170, 2290, STEEL)
    gate = s3d.group("rolling_gate_leaf", *leaf)
    s3d.joint("gate_slide", gate, on=s3d.bbox(track, "+Z"),
              kind="prismatic", axis="X", range=(0, 5200))
    parts.append(gate)

    return s3d.assembly("fence_chainlink_rolling_gate_6m", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/fence_chainlink_rolling_gate_6m.glb")
