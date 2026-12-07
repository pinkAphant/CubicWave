"""camp_tent_aframe_canvas — 2200x2600x1680 mm vintage olive-canvas A-frame ridge tent.

Rubber groundsheet tub floor (2100x2500x60), aluminium front/rear ridge poles with a
horizontal ridge bar at z=1662, pitched 22mm olive canvas side walls (lofted slabs)
enclosing a hollow interior, open triangular front doorway with twin rolled-up tied
door-flap cylinders, and 6 angled steel guy-pegs. Static.
Materials: rubber, aluminium, fabric, steel.
"""
import sand3d as s3d

RUBBER = ("rubber", "#2a2c2a")
ALU = ("aluminium", "#b9bec2")
CANVAS = ("fabric", "#6b6f3e")
CANVAS_DK = ("fabric", "#565a30")
STEEL = ("steel", "#7c8288")

FLOOR_T = 60
RIDGE_Z = 1680


def build():
    parts = []
    floor = s3d.box("groundsheet_tub", 2100, 2500, FLOOR_T)
    parts.append(s3d.material(s3d.at(floor, z=0), *RUBBER))

    with s3d.facets(10):
        for sy, tag in ((-1, "front"), (1, "rear")):
            pole = s3d.cylinder(f"ridge_pole_{tag}", 40, RIDGE_Z - FLOOR_T)
            parts.append(s3d.material(
                s3d.at(pole, y=sy * 1220, z=FLOOR_T), *ALU))
        ridge = s3d.cylinder("ridge_bar", 36, 2500)
        parts.append(s3d.material(
            s3d.at(ridge, y=1250, z=1662, rx=90), *ALU))

    # pitched side walls: 22mm canvas slabs lofted from ground foot to ridge
    for sx, tag in ((-1, "left"), (1, "right")):
        sec_lo = s3d.at(s3d.rect(22, 2500), x=sx * 1039, z=FLOOR_T)
        sec_hi = s3d.at(s3d.rect(22, 2500), x=sx * 11, z=1640)
        wall = s3d.loft(f"canvas_wall_{tag}", sec_lo, sec_hi)
        parts.append(s3d.material(wall, *CANVAS))

    # rear triangular canvas wall closing the back
    tri = s3d.poly([(-1028, 0), (1028, 0), (0, 1580)])
    rear = s3d.extrude("rear_wall_triangle", tri, 22)
    parts.append(s3d.material(s3d.at(rear, y=1262, z=FLOOR_T, rx=90), *CANVAS_DK))

    # twin rolled-up tied door-flap cylinders standing at the open front doorway
    with s3d.facets(10):
        for sx, tag in ((-1, "l"), (1, "r")):
            roll = s3d.cylinder(f"rolled_door_flap_{tag}", 110, 900)
            parts.append(s3d.material(
                s3d.at(roll, x=sx * 350, y=-1230, z=FLOOR_T), *CANVAS_DK))
            tie = s3d.torus(f"flap_tie_{tag}", 116, 24)
            parts.append(s3d.material(
                s3d.at(tie, x=sx * 350, y=-1230, z=500), *RUBBER))

    # 6 angled steel guy-pegs: 2 mid-side (lean out in X), 4 corners (lean out in Y);
    # each peg base overlaps the groundsheet tub edge so the whole tent reads connected
    for sx, tag in ((-1, "l"), (1, "r")):
        peg = s3d.box(f"guy_peg_side_{tag}", 30, 30, 200)
        parts.append(s3d.material(
            s3d.at(peg, x=sx * 1017, y=0, z=5.2, ry=sx * 20), *STEEL))
        for sy, t2 in ((-1, "f"), (1, "b")):
            peg = s3d.box(f"guy_peg_{tag}{t2}", 30, 30, 200)
            parts.append(s3d.material(
                s3d.at(peg, x=sx * 900, y=sy * 1217, z=5.2, rx=-sy * 20), *STEEL))
    return s3d.assembly("camp_tent_aframe_canvas", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/camp_tent_aframe_canvas.glb")
