"""sf_blast_door — 4800 x 600 x 3600 mm heavy twin-leaf hangar blast door.

Chamfered steel frame: side columns 600 x 600 x 3000 (x = +-2100, floor z 0)
stopping cleanly under the header, and a chamfered header 4800 x 600 x 600
(z 3000..3600). Twin door leaves 1780 x 300 x 3000 (y -150..150, 20 mm
centre gap) close the 3600 opening. Yellow/black hazard threshold strip
(z 0..40) runs in front of the leaves inside the doorway. Each leaf carries
three angled yellow chevrons and a stiffening rib; the right leaf has a
recessed lock panel (bezel frame + dark panel set 10 mm behind the leaf
face) with a yellow keycard slot.
"""
import sand3d as s3d

STEEL = ("steel", "#a8abb0")
LEAF = ("painted_metal", "#5E666E")
DARK = ("painted_metal", "#2E3238")
YELLOW = ("painted_metal", "#E8C21A")


def build():
    parts = []

    # Frame: side columns stopped at z 3000 under the chamfered header.
    for k, sx in enumerate((1, -1)):
        col = s3d.at(s3d.box(f"frame_column_{k}", 600, 600, 3000),
                     x=2100 * sx, z=0)
        parts.append(s3d.material(col, *STEEL))
    header = s3d.at(s3d.chamfer(s3d.box("frame_header", 4800, 600, 600),
                                120, "top side"), z=3000)
    parts.append(s3d.material(header, *STEEL))

    # Twin leaves, y -150..150, 20 mm centre gap.
    leaves = None
    for k, sx in enumerate((1, -1)):
        leaf = s3d.at(s3d.box(f"door_leaf_{k}", 1780, 300, 3000),
                      x=890 * sx, z=0)
        leaves = leaf if leaves is None else s3d.join(leaves, leaf)
    parts.append(s3d.material(leaves, *LEAF))

    # Stiffening ribs on both leaf faces.
    ribs = None
    for k, sx in enumerate((1, -1)):
        for j, rx in enumerate((-700, 0, 700)):
            rib = s3d.at(s3d.box(f"leaf_rib_{k}_{j}", 120, 340, 2960),
                         x=890 * sx + rx, z=0)
            ribs = rib if ribs is None else s3d.join(ribs, rib)
    parts.append(s3d.material(ribs, *STEEL))

    # Yellow/black hazard threshold strip inside the doorway, y 60..300.
    segs = []
    for k in range(8):
        col = YELLOW if k % 2 == 0 else DARK
        seg = s3d.at(s3d.box(f"threshold_seg_{k}", 450, 240, 40),
                     x=-1575 + 450 * k, y=180, z=0)
        segs.append(s3d.material(seg, *col))
    parts.append(s3d.group("threshold", *segs))

    # Angled yellow chevrons on each leaf front face (y 150..190).
    chevs = None
    for k, sx in enumerate((1, -1)):
        for j in range(3):
            ch = s3d.at(s3d.box(f"leaf_chevron_{k}_{j}", 380, 20, 90),
                        x=890 * sx, y=150, z=500 + 900 * j, rz=45)
            chevs = ch if chevs is None else s3d.join(chevs, ch)
    parts.append(s3d.material(chevs, *YELLOW))

    # Recessed lock panel on the right leaf: bezel frame + sunken panel.
    bezel = None
    for j, (w, h, dx, dz) in enumerate((
            (360, 60, 0, 240), (360, 60, 0, -240),
            (60, 420, -150, 0), (60, 420, 150, 0))):
        b = s3d.at(s3d.box(f"lock_bezel_{j}", w, 60, h),
                   x=1450 + dx, y=170, z=2400 + dz)
        bezel = b if bezel is None else s3d.join(bezel, b)
    parts.append(s3d.material(bezel, *STEEL))
    panel = s3d.at(s3d.box("lock_panel", 300, 40, 360), x=1450, y=160, z=2400)
    parts.append(s3d.material(panel, *DARK))
    slot = s3d.at(s3d.box("keycard_slot", 120, 50, 20), x=1450, y=165, z=2500)
    parts.append(s3d.material(slot, *YELLOW))

    return s3d.assembly("sf_blast_door", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/sf_blast_door.glb")
